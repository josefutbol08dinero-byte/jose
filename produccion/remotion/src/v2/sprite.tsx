import React, {useLayoutEffect, useMemo} from 'react';
import * as THREE from 'three';
import {renderToStaticMarkup} from 'react-dom/server';
import {useThree} from '@react-three/fiber';
import {continueRender, delayRender} from 'remotion';
import {Character, LightDefs} from './rig2';
import {Actor, Cam, buildCam, makeProj} from './engine';

// Los personajes viven DENTRO del mundo 3D: cada uno se dibuja (SVG) en una textura
// sobre un plano que mira a la cámara, proyecta sombra real y lo tapan los objetos 3D.

const BX0 = -420, BX1 = 420, BY0 = -860, BY1 = 150; // caja del personaje en unidades del rig (pies = 0,0)
const BW = BX1 - BX0, BH = BY1 - BY0;
const RIG_H = 678;

const aoTex = (() => {
	let t: THREE.CanvasTexture | null = null;
	return () => {
		if (t) return t;
		const c = document.createElement('canvas');
		c.width = c.height = 128;
		const g = c.getContext('2d')!;
		const gr = g.createRadialGradient(64, 64, 4, 64, 64, 62);
		gr.addColorStop(0, 'rgba(0,0,0,1)');
		gr.addColorStop(0.5, 'rgba(0,0,0,0.55)');
		gr.addColorStop(1, 'rgba(0,0,0,0)');
		g.fillStyle = gr;
		g.fillRect(0, 0, 128, 128);
		t = new THREE.CanvasTexture(c);
		return t;
	};
})();

export function keyDir(c: Cam) {
	const t = new THREE.Vector3(...c.tgt), p = new THREE.Vector3(...c.pos);
	const back = p.clone().sub(t); back.y = 0;
	if (back.lengthSq() < 1e-6) back.set(0, 0, 1);
	back.normalize();
	const side = new THREE.Vector3(back.z, 0, -back.x);
	return back.multiplyScalar(0.55).add(side.multiplyScalar(0.95)).add(new THREE.Vector3(0, 1.3, 0)).normalize();
}

// un solo redibujado de la escena cuando TODAS las texturas del cuadro están listas
const batches = new Map<unknown, {pending: number; waiters: (() => void)[]}>();
const batchOf = (k: unknown) => { let b = batches.get(k); if (!b) { b = {pending: 0, waiters: []}; batches.set(k, b); } return b; };

const Sprite: React.FC<{a: Actor; f: number; light: string; c: Cam}> = ({a, f, light, c}) => {
	const {advance} = useThree();
	const h = (a.height ?? 1.75) * (a.scaleMul ?? 1);
	const mPerU = h / RIG_H;
	// resolución según el tamaño en pantalla (nítido en primeros planos)
	const P = makeProj(buildCam(c));
	const feet = P(a.at), top = P([a.at[0], a.at[1] + h, a.at[2]]);
	const sScreen = Math.abs(feet.y - top.y) / RIG_H;
	const k = Math.min(3.2, Math.max(0.35, Math.ceil(sScreen * 1.25 * 4) / 4));
	const pw = Math.round(BW * k), ph = Math.round(BH * k);

	const {tex, canvas} = useMemo(() => {
		const cv = document.createElement('canvas');
		cv.width = 4; cv.height = 4;
		const t = new THREE.CanvasTexture(cv);
		t.colorSpace = THREE.SRGBColorSpace;
		t.anisotropy = 8;
		return {tex: t, canvas: cv};
	}, []);

	const {at: _at, after: _af, before: _bf, height: _h, jump: _j, shadow: _s, scaleMul: _sm, id: _id, ...cp} = a;
	const markup = renderToStaticMarkup(
		<svg xmlns="http://www.w3.org/2000/svg" width={pw} height={ph} viewBox={`${BX0} ${BY0} ${BW} ${BH}`}>
			<LightDefs />
			<Character {...cp} headTilt={a.headTilt ?? Math.sin((f + (a.seed ?? 0) * 23) * 0.055) * 3.5} x={0} y={0} s={1} frame={f + (a.seed ?? 0) * 7} light={a.light ?? light} />
		</svg>,
	);

	useLayoutEffect(() => {
		const hd = delayRender('sprite ' + a.id);
		const B = batchOf(advance);
		B.pending++;
		const img = new Image();
		let done = false;
		const fin = () => {
			if (done) return;
			done = true;
			B.pending--;
			B.waiters.push(() => continueRender(hd));
			if (B.pending <= 0) {
				B.pending = 0;
				advance(performance.now());
				const w = B.waiters.splice(0);
				w.forEach((x) => x());
			}
		};
		img.onload = () => {
			if (canvas.width !== pw || canvas.height !== ph) { canvas.width = pw; canvas.height = ph; tex.dispose(); }
			const g = canvas.getContext('2d')!;
			g.clearRect(0, 0, pw, ph);
			g.drawImage(img, 0, 0, pw, ph);
			tex.needsUpdate = true;
			fin();
		};
		img.onerror = (e) => { console.error('sprite error', a.id, e); fin(); };
		img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(markup);
		return fin;
	}, [markup, pw, ph]);

	const lift = (a.jump ?? 0) * mPerU;
	const yaw = Math.atan2(c.pos[0] - a.at[0], c.pos[2] - a.at[2]);
	const w = BW * mPerU, hh = BH * mPerU;
	const cy = (-(BY0 + BY1) / 2) * mPerU;
	// sombra plana nítida sobre el piso (proyección del mismo dibujo según la luz principal)
	const L = keyDir(c);
	const shadowM = new THREE.Matrix4().set(
		1, -L.x / L.y, 0, 0,
		0, 0, 0, 0,
		0, -L.z / L.y, 1, 0,
		0, 0, 0, 1,
	).multiply(new THREE.Matrix4().makeTranslation(0, lift, 0)).multiply(new THREE.Matrix4().makeRotationY(yaw)).multiply(new THREE.Matrix4().makeTranslation(0, cy, 0));
	return (
		<group position={[a.at[0], a.at[1], a.at[2]]}>
			<mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.004, 0]} renderOrder={1}>
				<planeGeometry args={[0.95 * h / 1.75, 0.6 * h / 1.75]} />
				<meshBasicMaterial map={aoTex()} transparent opacity={(a.shadow ?? 0.42) * 0.8 * Math.max(0.3, 1 - lift / 0.6)} depthWrite={false} toneMapped={false} fog={false} color="#000" />
			</mesh>
			<group position={[0, 0.006, 0]}>
				<mesh matrixAutoUpdate={false} matrix={shadowM} renderOrder={1}>
					<planeGeometry args={[w, hh]} />
					<meshBasicMaterial color="#000" map={tex} transparent opacity={0.46 * Math.min(1, (a.shadow ?? 0.42) / 0.42)} depthWrite={false} side={THREE.DoubleSide} toneMapped={false} fog={false} polygonOffset polygonOffsetFactor={-2} />
				</mesh>
			</group>
			<group rotation={[0, yaw, 0]} position={[0, lift, 0]}>
				<mesh position={[0, cy, 0]} castShadow renderOrder={2}>
					<planeGeometry args={[w, hh]} />
					<meshBasicMaterial map={tex} transparent alphaTest={0.35} side={THREE.DoubleSide} shadowSide={THREE.DoubleSide} toneMapped={false} fog={false} />
				</mesh>
			</group>
		</group>
	);
};

export const ActorSprites: React.FC<{actors: Actor[]; f: number; light: string; c: Cam}> = ({actors, f, light, c}) => (
	<>{actors.map((a) => <Sprite key={a.id} a={a} f={f} light={light} c={c} />)}</>
);

/** luz principal "de sol" desde el lado de la cámara: las sombras de los personajes caen sobre el escenario */
export const KeyLight: React.FC<{c: Cam; i: number}> = ({c, i}) => {
	const t = new THREE.Vector3(...c.tgt);
	const dir = keyDir(c);
	const tgt = useMemo(() => new THREE.Object3D(), []);
	tgt.position.copy(t); tgt.updateMatrixWorld();
	const pos = t.clone().add(dir.multiplyScalar(9));
	return (
		<>
			<primitive object={tgt} />
			<directionalLight position={pos.toArray()} target={tgt} intensity={i} color="#fff6e8" castShadow shadow-mapSize={[2048, 2048]}
				shadow-camera-left={-5} shadow-camera-right={5} shadow-camera-top={5} shadow-camera-bottom={-5} shadow-camera-near={0.5} shadow-camera-far={30} shadow-bias={-0.0006} shadow-normalBias={0.02} />
		</>
	);
};
