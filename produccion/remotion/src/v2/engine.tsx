import React, {useMemo} from 'react';
import * as THREE from 'three';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {AbsoluteFill, Easing, useCurrentFrame} from 'remotion';
import {Character, CharProps, LightDefs, armPoints, HEAD_Y} from './rig2';

export const W = 1080, H = 1920, FPS = 30;
export type V3 = [number, number, number];
export type CamKey = {f: number; pos: V3; tgt: V3; fov?: number};
export type Cam = {pos: V3; tgt: V3; fov: number; roll: number};

const eio = Easing.inOut(Easing.cubic);
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const lerp3 = (a: V3, b: V3, t: number): V3 => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];

/** cámara interpolada por keyframes + "cámara en mano" sutil + temblor */
export function camAt(f: number, keys: CamKey[], shake = 0, hand = 1): Cam {
	let c: {pos: V3; tgt: V3; fov: number};
	if (f <= keys[0].f) c = {pos: keys[0].pos, tgt: keys[0].tgt, fov: keys[0].fov ?? 45};
	else if (f >= keys[keys.length - 1].f) { const k = keys[keys.length - 1]; c = {pos: k.pos, tgt: k.tgt, fov: k.fov ?? 45}; }
	else {
		let i = 0;
		while (f > keys[i + 1].f) i++;
		const a = keys[i], b = keys[i + 1];
		const t = eio((f - a.f) / Math.max(1, b.f - a.f));
		c = {pos: lerp3(a.pos, b.pos, t), tgt: lerp3(a.tgt, b.tgt, t), fov: lerp(a.fov ?? 45, b.fov ?? 45, t)};
	}
	const hx = (Math.sin(f * 0.071) + Math.sin(f * 0.13) * 0.5) * 0.012 * hand;
	const hy = (Math.cos(f * 0.083) + Math.sin(f * 0.17) * 0.4) * 0.01 * hand;
	const sx = shake ? (Math.sin(f * 2.3) + Math.sin(f * 3.9) * 0.5) * shake * 0.02 : 0;
	const sy = shake ? Math.cos(f * 2.9) * shake * 0.02 : 0;
	return {pos: [c.pos[0] + hx + sx, c.pos[1] + hy + sy, c.pos[2]], tgt: [c.tgt[0] + hx * 0.5, c.tgt[1] + hy * 0.5, c.tgt[2]], fov: c.fov, roll: shake ? Math.sin(f * 1.7) * shake * 0.004 : 0};
}

export function buildCam(c: Cam) {
	const cam = new THREE.PerspectiveCamera(c.fov, W / H, 0.02, 300);
	cam.position.set(...c.pos);
	cam.lookAt(new THREE.Vector3(...c.tgt));
	cam.rotateZ(c.roll);
	cam.updateMatrixWorld();
	cam.updateProjectionMatrix();
	return cam;
}

export type Proj = (p: V3) => {x: number; y: number; z: number; ok: boolean};
export function makeProj(cam: THREE.PerspectiveCamera): Proj {
	return (p) => {
		const v = new THREE.Vector3(...p).project(cam);
		return {x: ((v.x + 1) / 2) * W, y: ((1 - v.y) / 2) * H, z: v.z, ok: v.z < 1 && v.z > -1};
	};
}

const CamSync: React.FC<{c: Cam}> = ({c}) => {
	const {camera} = useThree();
	const pc = camera as THREE.PerspectiveCamera;
	pc.fov = c.fov; pc.near = 0.02; pc.far = 300;
	pc.position.set(...c.pos);
	pc.lookAt(new THREE.Vector3(...c.tgt));
	pc.rotateZ(c.roll);
	pc.updateProjectionMatrix();
	return null;
};

export const Canvas3D: React.FC<{c: Cam; children: React.ReactNode; transparent?: boolean; style?: React.CSSProperties; shadows?: boolean}> = ({c, children, transparent, style, shadows = true}) => (
	<ThreeCanvas width={W} height={H} style={{position: 'absolute', inset: 0, filter: transparent ? undefined : 'saturate(1.22) contrast(1.05)', ...style}} shadows={shadows} gl={{antialias: true, alpha: !!transparent, preserveDrawingBuffer: true, toneMapping: THREE.NeutralToneMapping, toneMappingExposure: 1.05}} camera={{fov: c.fov, near: 0.02, far: 300}}>
		<CamSync c={c} />
		{children}
	</ThreeCanvas>
);

// ---------- actores proyectados ----------
export type Actor = Omit<CharProps, 'x' | 'y' | 's' | 'frame'> & {
	id: string; at: V3; height?: number; jump?: number; shadow?: number; scaleMul?: number;
	after?: (P: ActorScreen) => React.ReactNode; // dibujos atados al actor (en pantalla)
	before?: (P: ActorScreen) => React.ReactNode;
};
export type ActorScreen = {x: number; y: number; s: number; flip: boolean; z: number; hand: (side: 1 | -1) => {x: number; y: number}; mouth: {x: number; y: number}; head: {x: number; y: number}};

export function screenOf(a: Actor, P: Proj): ActorScreen | null {
	const h = a.height ?? 1.75;
	const feet = P(a.at), top = P([a.at[0], a.at[1] + h, a.at[2]]);
	if (!feet.ok) return null;
	const s = ((feet.y - top.y) / 678) * (a.scaleMul ?? 1);
	const flip = !!a.flip;
	const y = feet.y;
	const tr = (lx: number, ly: number) => ({x: feet.x + (flip ? -lx : lx) * s, y: y + ly * s});
	return {
		x: feet.x, y, s, flip, z: feet.z,
		hand: (side) => { const ap = armPoints(side, (side === 1 ? a.armR : a.armL) ?? [10, 6]); return tr(ap.hx, ap.hy - (a.jump ?? 0) / Math.max(s, 1e-3) * 0); },
		mouth: tr(0, HEAD_Y + 66), head: tr(0, HEAD_Y),
	};
}

/** sombra de contacto en perspectiva: elipse proyectada sobre el piso */
const ContactShadow: React.FC<{a: Actor; P: Proj; lift: number}> = ({a, P, lift}) => {
	const pts: string[] = [];
	const rx = 0.36, rz = 0.26;
	for (let i = 0; i < 20; i++) {
		const t = (i / 20) * Math.PI * 2;
		const q = P([a.at[0] + Math.cos(t) * rx, a.at[1] + 0.002, a.at[2] + Math.sin(t) * rz]);
		pts.push(`${q.x},${q.y}`);
	}
	const op = (a.shadow ?? 0.42) * Math.max(0.25, 1 - lift / 300);
	return <polygon points={pts.join(' ')} fill="#140a04" opacity={op} filter="url(#soft)" />;
};

export const ActorLayer: React.FC<{actors: Actor[]; P: Proj; f: number; light: string; between?: {z: number; node: React.ReactNode}[]}> = ({actors, P, f, light, between = []}) => {
	const items = actors.map((a) => ({a, sc: screenOf(a, P)})).filter((x) => x.sc) as {a: Actor; sc: ActorScreen}[];
	type Item = {z: number; node: React.ReactNode};
	const list: Item[] = [];
	for (const {a, sc} of items) {
		const lift = (a.jump ?? 0) * sc.s;
		list.push({z: sc.z, node: (
			<g key={a.id}>
				<ContactShadow a={a} P={P} lift={lift} />
				{a.before?.(sc)}
				<Character {...a} x={sc.x} y={sc.y - lift} s={sc.s} frame={f + (a.seed ?? 0) * 7} light={a.light ?? light} />
				{a.after?.({...sc, y: sc.y - lift})}
			</g>
		)});
	}
	for (const b of between) list.push(b);
	list.sort((p, q) => q.z - p.z);
	return <>{list.map((x, i) => <React.Fragment key={i}>{x.node}</React.Fragment>)}</>;
};

export const Svg: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
	<svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', inset: 0, overflow: 'visible', ...style}}><LightDefs />{children}</svg>
);

// ---------- utilidades de texturas procedurales (deterministas) ----------
export function rng(seed: number) {
	let a = seed >>> 0;
	return () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
const texCache = new Map<string, THREE.CanvasTexture>();
export function canvasTex(key: string, w: number, h: number, draw: (g: CanvasRenderingContext2D, w: number, h: number) => void, repeat?: [number, number]) {
	const k = key + (repeat ? repeat.join('x') : '');
	if (texCache.has(k)) return texCache.get(k)!;
	const c = document.createElement('canvas');
	c.width = w; c.height = h;
	const g = c.getContext('2d')!;
	draw(g, w, h);
	const t = new THREE.CanvasTexture(c);
	t.colorSpace = THREE.SRGBColorSpace;
	t.anisotropy = 8;
	if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); }
	texCache.set(k, t);
	return t;
}
export function grime(g: CanvasRenderingContext2D, w: number, h: number, seed: number, amount = 0.08, n = 900, maxS = 40) {
	amount *= 0.45;
	const r = rng(seed);
	for (let i = 0; i < n; i++) {
		g.fillStyle = r() > 0.5 ? `rgba(0,0,0,${amount * r()})` : `rgba(255,255,255,${amount * 0.6 * r()})`;
		const s = 1 + r() * maxS;
		g.beginPath(); g.ellipse(r() * w, r() * h, s, s * (0.3 + r()), r() * 3, 0, Math.PI * 2); g.fill();
	}
}

export const useF = () => useCurrentFrame();
export const memo = useMemo;

/** Grano + viñeta + corrección de color final por plano */
export const Finish: React.FC<{vignette?: number; warm?: number}> = ({vignette = 0.55, warm = 0}) => {
	const f = useCurrentFrame();
	return (
		<>
			{warm !== 0 && <AbsoluteFill style={{background: warm > 0 ? `rgba(255,170,80,${warm})` : `rgba(80,140,255,${-warm})`, mixBlendMode: 'soft-light', pointerEvents: 'none'}} />}
			<AbsoluteFill style={{background: `radial-gradient(ellipse 80% 62% at 50% 46%, rgba(0,0,0,0) 52%, rgba(0,0,0,${vignette}) 100%)`, pointerEvents: 'none'}} />
			<AbsoluteFill style={{opacity: 0.025, mixBlendMode: 'overlay', pointerEvents: 'none'}}>
				<svg width={W} height={H}><filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={f % 10} /></filter><rect width={W} height={H} filter="url(#gr)" /></svg>
			</AbsoluteFill>
		</>
	);
};
