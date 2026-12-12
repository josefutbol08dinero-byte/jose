import React, {useMemo} from 'react';
import {ThreeCanvas} from '@remotion/three';
import {useCurrentFrame} from 'remotion';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import {W, H} from './lib';

// Escenario 3D hecho 100% en código: túnel del estómago con pliegues (rugae),
// superficie húmeda, niebla roja, luz de endoscopio y bacterias que brillan.

const PTS = [
	[0, 0, 0], [2, 0.6, -10], [-1.5, -0.5, -20], [1.8, 1.2, -30], [-2, 0, -40], [1, -1, -50], [0, 0.5, -60], [-1.5, 1, -70],
].map((p) => new THREE.Vector3(p[0], p[1], p[2]));
const CURVE = new THREE.CatmullRomCurve3(PTS);
const R = 3.2;

function rng(seed: number) {
	let s = seed;
	return () => ((s = (s * 16807) % 2147483647) / 2147483647);
}

const Tunnel: React.FC<{inflame: number}> = ({inflame}) => {
	const {geo, colors} = useMemo(() => {
		const tub = 520, rad = 96;
		const g = new THREE.TubeGeometry(CURVE, tub, R, rad, false);
		const pos = g.attributes.position as THREE.BufferAttribute;
		const nor = g.attributes.normal as THREE.BufferAttribute;
		const col = new Float32Array(pos.count * 3);
		const base = new THREE.Color('#d2606a'), deep = new THREE.Color('#7a1d2b'), pale = new THREE.Color('#f2a3a0');
		for (let i = 0; i <= tub; i++) {
			for (let j = 0; j <= rad; j++) {
				const k = i * (rad + 1) + j;
				const u = i / tub, v = (j / rad) * Math.PI * 2;
				// pliegues longitudinales serpenteantes + ondulación transversal + detalle fino
				const fold = Math.pow(Math.abs(Math.sin(v * 7 + Math.sin(u * 40) * 0.9 + Math.sin(u * 13) * 0.5)), 3);
				const ripple = Math.sin(u * 180 + v * 3) * 0.05 + Math.sin(u * 420 + v * 11) * 0.02;
				const d = -(fold * 0.75 + ripple);
				pos.setXYZ(k, pos.getX(k) + nor.getX(k) * d, pos.getY(k) + nor.getY(k) * d, pos.getZ(k) + nor.getZ(k) * d);
				const c = deep.clone().lerp(base, 0.35 + fold * 0.65).lerp(pale, Math.max(0, fold - 0.85) * 2.5);
				col[k * 3] = c.r; col[k * 3 + 1] = c.g; col[k * 3 + 2] = c.b;
			}
		}
		g.setAttribute('color', new THREE.BufferAttribute(col, 3));
		g.computeVertexNormals();
		return {geo: g, colors: col};
	}, []);
	return (
		<mesh geometry={geo}>
			<meshPhysicalMaterial vertexColors side={THREE.BackSide} roughness={0.32} clearcoat={1} clearcoatRoughness={0.15} sheen={0.6} sheenColor={new THREE.Color('#ffb0b0')} emissive={new THREE.Color('#9a0f1c')} emissiveIntensity={0.1 + inflame * 0.45} />
		</mesh>
	);
};

const Bacteria: React.FC<{reveal: number; f: number}> = ({reveal, f}) => {
	const items = useMemo(() => {
		const r = rng(7);
		return Array.from({length: 220}).map(() => {
			const u = 0.06 + r() * 0.32;
			const ang = r() * Math.PI * 2;
			const p = CURVE.getPointAt(u);
			const tan = CURVE.getTangentAt(u);
			const nrm = new THREE.Vector3(0, 1, 0).cross(tan).normalize();
			const bin = tan.clone().cross(nrm).normalize();
			const rr = R - 0.95 - r() * 0.3;
			const pos = p.clone().add(nrm.multiplyScalar(Math.cos(ang) * rr)).add(bin.multiplyScalar(Math.sin(ang) * rr));
			return {pos, rot: [r() * 6, r() * 6, r() * 6] as [number, number, number], s: 0.2 + r() * 0.14, ph: r() * 6, th: r()};
		});
	}, []);
	return (
		<group>
			{items.map((b, i) => {
				const vis = b.th < reveal ? 1 : 0;
				if (!vis) return null;
				const wig = Math.sin(f * 0.25 + b.ph) * 0.4;
				return (
					<group key={i} position={b.pos} rotation={[b.rot[0] + wig, b.rot[1], b.rot[2]]} scale={b.s}>
						<mesh rotation={[0, 0, Math.PI / 2]}>
							<capsuleGeometry args={[0.45, 1.6, 6, 14]} />
							<meshStandardMaterial color="#4fcf22" emissive="#1f9e0c" emissiveIntensity={0.7 + 0.3 * Math.sin(f * 0.2 + b.ph)} roughness={0.3} />
						</mesh>
						{[0, 1, 2].map((k) => (
							<mesh key={k} position={[-1.7 - k * 0.55, Math.sin(f * 0.6 + k + b.ph) * 0.25, 0]}>
								<sphereGeometry args={[0.12, 8, 8]} />
								<meshStandardMaterial color="#7be04a" emissive="#2a9e10" emissiveIntensity={0.6} />
							</mesh>
						))}
					</group>
				);
			})}
		</group>
	);
};

const Rig: React.FC<{t: number; f: number; sway: number}> = ({t, f, sway}) => {
	const {camera} = useThree();
	const p = CURVE.getPointAt(Math.min(t, 0.97));
	const look = CURVE.getPointAt(Math.min(t + 0.03, 0.99));
	p.x += Math.sin(f * 0.05) * sway; p.y += Math.cos(f * 0.04) * sway * 0.7;
	camera.position.copy(p);
	camera.lookAt(look);
	camera.rotateZ(Math.sin(f * 0.02) * 0.15);
	return <pointLight position={[p.x, p.y + 0.3, p.z]} intensity={60} distance={30} decay={1.6} color="#fff1e6" />;
};

export const Stomach: React.FC<{dur: number; speed?: number; start?: number; reveal?: number; inflame?: number; sway?: number; fov?: number}> = ({dur, speed = 0.35, start = 0.02, reveal = 1, inflame = 0, sway = 0.5, fov = 78}) => {
	const f = useCurrentFrame();
	const t = start + (f / dur) * speed;
	return (
		<ThreeCanvas width={W} height={H} style={{position: 'absolute', inset: 0}} camera={{fov, near: 0.05, far: 60}} gl={{antialias: true}}>
			<color attach="background" args={['#2a0508']} />
			<fog attach="fog" args={['#3a070c', 2, 22]} />
			<ambientLight intensity={0.35} color="#ff9a9a" />
			<Rig t={t} f={f} sway={sway} />
			<Tunnel inflame={inflame} />
			<Bacteria reveal={reveal} f={f} />
		</ThreeCanvas>
	);
};
