import React, {useMemo} from 'react';
import * as THREE from 'three';
import {canvasTex, grime, rng} from './engine';

// ======================= materiales y texturas =======================
const glassMat = () => new THREE.MeshPhysicalMaterial({color: '#e6f6ff', transparent: true, opacity: 0.26, roughness: 0.04, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.02, depthWrite: false, side: THREE.DoubleSide});

const tileTex = () => canvasTex('tile', 1024, 1024, (g, w, h) => {
	const n = 8, s = w / n;
	for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
		g.fillStyle = (i + j) % 2 ? '#d9d2bd' : '#5f7a6b';
		g.fillRect(i * s, j * s, s, s);
	}
	grime(g, w, h, 3, 0.1, 1400);
	g.strokeStyle = 'rgba(40,30,20,0.5)'; g.lineWidth = 4;
	for (let i = 0; i <= n; i++) { g.beginPath(); g.moveTo(i * s, 0); g.lineTo(i * s, h); g.stroke(); g.beginPath(); g.moveTo(0, i * s); g.lineTo(w, i * s); g.stroke(); }
}, [3, 4]);

const plasterTex = (key: string, top: string, bottom: string, split = 0.72) => canvasTex(key, 1024, 512, (g, w, h) => {
	g.fillStyle = top; g.fillRect(0, 0, w, h * split);
	g.fillStyle = bottom; g.fillRect(0, h * split, w, h);
	g.fillStyle = 'rgba(0,0,0,0.25)'; g.fillRect(0, h * split - 6, w, 10);
	g.fillStyle = 'rgba(255,255,255,0.18)'; g.fillRect(0, h * split - 10, w, 4);
	grime(g, w, h, key.length, 0.05, 2500, 8);
	const grd = g.createLinearGradient(0, 0, 0, h); grd.addColorStop(0, 'rgba(0,0,0,0.25)'); grd.addColorStop(0.3, 'rgba(0,0,0,0)');
	g.fillStyle = grd; g.fillRect(0, 0, w, h);
});

const woodTex = (key: string, base: string, dark: string, planks = 8, vertical = false) => canvasTex(key, 1024, 1024, (g, w, h) => {
	g.fillStyle = base; g.fillRect(0, 0, w, h);
	const r = rng(key.length * 7);
	const pw = (vertical ? w : h) / planks;
	for (let i = 0; i < planks; i++) {
		g.fillStyle = `rgba(0,0,0,${0.05 + r() * 0.12})`;
		if (vertical) g.fillRect(i * pw, 0, pw, h); else g.fillRect(0, i * pw, w, pw);
		g.strokeStyle = dark; g.lineWidth = 4;
		g.beginPath(); if (vertical) { g.moveTo(i * pw, 0); g.lineTo(i * pw, h); } else { g.moveTo(0, i * pw); g.lineTo(w, i * pw); } g.stroke();
		for (let k = 0; k < 14; k++) {
			g.strokeStyle = `rgba(40,20,5,${0.08 + r() * 0.1})`; g.lineWidth = 1 + r() * 2;
			g.beginPath();
			const o = i * pw + r() * pw;
			if (vertical) { g.moveTo(o, 0); g.bezierCurveTo(o + 8, h * 0.3, o - 8, h * 0.6, o + 4, h); } else { g.moveTo(0, o); g.bezierCurveTo(w * 0.3, o + 8, w * 0.6, o - 8, w, o + 4); }
			g.stroke();
		}
	}
	grime(g, w, h, key.length + 2, 0.05, 300);
});

const drawerTex = () => canvasTex('drawers', 1024, 256, (g, w, h) => {
	g.fillStyle = '#7b5233'; g.fillRect(0, 0, w, h);
	const n = 6, dw = w / n;
	for (let i = 0; i < n; i++) {
		g.fillStyle = '#8d6040'; g.fillRect(i * dw + 10, 14, dw - 20, h * 0.42);
		g.fillRect(i * dw + 10, h * 0.5 + 6, dw - 20, h * 0.42);
		g.strokeStyle = '#3d2615'; g.lineWidth = 5;
		g.strokeRect(i * dw + 10, 14, dw - 20, h * 0.42); g.strokeRect(i * dw + 10, h * 0.5 + 6, dw - 20, h * 0.42);
		g.fillStyle = '#c9a25a'; g.fillRect(i * dw + dw / 2 - 18, 50, 36, 9); g.fillRect(i * dw + dw / 2 - 18, h * 0.5 + 42, 36, 9);
	}
	grime(g, w, h, 11, 0.07, 300);
});

const blindsTex = () => canvasTex('blinds', 256, 512, (g, w, h) => {
	const grd = g.createLinearGradient(0, 0, w, h); grd.addColorStop(0, '#fff6dc'); grd.addColorStop(1, '#ffc977');
	g.fillStyle = grd; g.fillRect(0, 0, w, h);
	for (let y = 0; y < h; y += 22) { g.fillStyle = 'rgba(120,70,20,0.35)'; g.fillRect(0, y + 15, w, 5); }
	g.fillStyle = 'rgba(70,40,10,0.5)'; g.fillRect(w / 2 - 5, 0, 10, h);
});

const shaftTex = () => canvasTex('shaft', 64, 512, (g, w, h) => {
	const grd = g.createLinearGradient(0, 0, 0, h); grd.addColorStop(0, 'rgba(255,220,160,0.9)'); grd.addColorStop(1, 'rgba(255,220,160,0)');
	g.fillStyle = grd; g.fillRect(0, 0, w, h);
	const gx = g.createLinearGradient(0, 0, w, 0); gx.addColorStop(0, 'rgba(0,0,0,1)'); gx.addColorStop(0.2, 'rgba(0,0,0,0)'); gx.addColorStop(0.8, 'rgba(0,0,0,0)'); gx.addColorStop(1, 'rgba(0,0,0,1)');
	g.globalCompositeOperation = 'destination-out'; g.fillStyle = gx; g.fillRect(0, 0, w, h);
});

const posterTex = () => canvasTex('poster', 512, 720, (g, w, h) => {
	g.fillStyle = '#f2ead2'; g.fillRect(0, 0, w, h);
	g.fillStyle = '#7a2b23'; g.font = 'bold 54px sans-serif'; g.textAlign = 'center'; g.fillText('ANATOMÍA', w / 2, 80);
	g.fillStyle = '#e48e8a'; g.strokeStyle = '#7a2b23'; g.lineWidth = 8;
	g.beginPath(); g.moveTo(170, 200); g.bezierCurveTo(420, 150, 430, 420, 300, 520); g.bezierCurveTo(220, 580, 120, 560, 150, 470); g.bezierCurveTo(250, 450, 260, 330, 170, 300); g.closePath(); g.fill(); g.stroke();
	g.beginPath(); g.moveTo(180, 120); g.lineTo(175, 205); g.stroke();
	g.fillStyle = '#333'; g.font = '28px sans-serif';
	['Esófago', 'Estómago', 'Píloro'].forEach((t, i) => g.fillText(t, 380, 230 + i * 130));
	grime(g, w, h, 5, 0.06, 200);
});

const periodicTex = () => canvasTex('periodic', 720, 480, (g, w, h) => {
	g.fillStyle = '#f4f1e6'; g.fillRect(0, 0, w, h);
	const cols = ['#f4a261', '#2a9d8f', '#e9c46a', '#e76f51', '#8ab17d', '#90caf9'];
	const r = rng(9);
	for (let i = 0; i < 18; i++) for (let j = 0; j < 7; j++) {
		if (j === 0 && i > 0 && i < 17) continue;
		if ((j === 1 || j === 2) && i > 1 && i < 12) continue;
		g.fillStyle = cols[Math.floor(r() * cols.length)]; g.fillRect(20 + i * 38, 40 + j * 58, 34, 52);
	}
	g.fillStyle = '#333'; g.font = 'bold 26px sans-serif'; g.fillText('TABLA PERIÓDICA', 240, 30);
});

const chalkTex = (variant: 'v1' | 'v2') => canvasTex('chalk' + variant, 2048, 760, (g, w, h) => {
	g.fillStyle = '#23432f'; g.fillRect(0, 0, w, h);
	grime(g, w, h, 21, 0.05, 2500, 6);
	// borrones de tiza
	g.fillStyle = 'rgba(255,255,255,0.05)';
	for (let i = 0; i < 14; i++) { g.beginPath(); g.ellipse(100 + i * 140, 380 + Math.sin(i) * 200, 160, 60, 0.3, 0, Math.PI * 2); g.fill(); }
	g.strokeStyle = 'rgba(250,250,240,0.9)'; g.lineWidth = 9; g.lineCap = 'round';
	// estómago
	g.beginPath(); g.moveTo(260, 150); g.bezierCurveTo(560, 90, 600, 470, 430, 590); g.bezierCurveTo(320, 660, 180, 620, 220, 520); g.bezierCurveTo(360, 500, 370, 330, 250, 300); g.stroke();
	g.beginPath(); g.moveTo(250, 60); g.lineTo(255, 150); g.stroke();
	g.fillStyle = 'rgba(250,250,240,0.92)'; g.font = 'bold 120px sans-serif'; g.textAlign = 'left';
	if (variant === 'v1') {
		g.fillText('ÚLCERA = ESTRÉS', 760, 330);
		g.font = 'bold 70px sans-serif'; g.fillText('(¡obvio!)', 1000, 470);
	} else {
		g.fillText('ÚLCERA =', 760, 300);
		g.font = 'bold 90px sans-serif'; g.fillStyle = 'rgba(250,250,240,0.5)'; g.fillText('ESTRÉS', 1420, 300);
		g.strokeStyle = 'rgba(255,90,90,0.95)'; g.lineWidth = 14; g.beginPath(); g.moveTo(1400, 230); g.lineTo(1800, 320); g.stroke();
		g.fillStyle = 'rgba(140,255,120,0.95)'; g.font = 'bold 130px sans-serif'; g.fillText('BACTERIA', 900, 520);
	}
	g.strokeStyle = 'rgba(250,250,240,0.7)'; g.lineWidth = 7;
	g.beginPath(); g.moveTo(560, 330); g.lineTo(720, 300); g.stroke(); g.beginPath(); g.moveTo(700, 280); g.lineTo(722, 300); g.lineTo(696, 318); g.stroke();
});

const curtainTex = () => canvasTex('curtain', 512, 512, (g, w, h) => {
	const grd = g.createLinearGradient(0, 0, w, 0);
	for (let i = 0; i <= 8; i++) { grd.addColorStop(i / 8, i % 2 ? '#0e1a52' : '#2a3f9a'); }
	g.fillStyle = grd; g.fillRect(0, 0, w, h);
	grime(g, w, h, 33, 0.05, 300);
});

const bannerTex = () => canvasTex('banner', 1024, 1024, (g, w, h) => {
	g.clearRect(0, 0, w, h);
	const grd = g.createRadialGradient(w / 2, h / 2, 60, w / 2, h / 2, 480); grd.addColorStop(0, '#ffe8a0'); grd.addColorStop(0.7, '#d9a530'); grd.addColorStop(1, '#8a5a10');
	g.fillStyle = grd; g.beginPath(); g.arc(w / 2, h / 2, 470, 0, Math.PI * 2); g.fill();
	g.strokeStyle = '#fff2c0'; g.lineWidth = 14; g.beginPath(); g.arc(w / 2, h / 2, 420, 0, Math.PI * 2); g.stroke();
	g.fillStyle = '#5a3a08'; g.textAlign = 'center'; g.font = 'bold 110px serif'; g.fillText('PREMIO', w / 2, h / 2 - 20); g.fillText('NOBEL', w / 2, h / 2 + 100);
	g.font = 'bold 56px serif'; g.fillText('MEDICINA · 2005', w / 2, h / 2 + 200);
	g.font = 'bold 70px serif'; g.fillText('★', w / 2, h / 2 - 170);
});

const gradTex = (key: string, c: string) => canvasTex(key, 32, 256, (g, w, h) => {
	const grd = g.createLinearGradient(0, 0, 0, h); grd.addColorStop(0, c); grd.addColorStop(1, 'rgba(0,0,0,0)');
	g.fillStyle = grd; g.fillRect(0, 0, w, h);
});

// ======================= piezas =======================
const Box: React.FC<{p: [number, number, number]; s: [number, number, number]; c?: string; map?: THREE.Texture; rough?: number; metal?: number; cast?: boolean; emissive?: string; ei?: number}> = ({p, s, c = '#888', map, rough = 0.7, metal = 0, cast = true, emissive, ei}) => (
	<mesh position={p} castShadow={cast} receiveShadow>
		<boxGeometry args={s} />
		<meshStandardMaterial color={map ? '#ffffff' : c} map={map} roughness={rough} metalness={metal} emissive={emissive ? new THREE.Color(emissive) : undefined} emissiveIntensity={ei ?? 0} />
	</mesh>
);

const flaskGeo = (() => {
	let g: THREE.LatheGeometry | null = null;
	return () => g ?? (g = new THREE.LatheGeometry([[0, 0], [0.09, 0], [0.1, 0.012], [0.1, 0.03], [0.036, 0.17], [0.03, 0.2], [0.035, 0.21]].map(([x, y]) => new THREE.Vector2(x, y)), 32));
})();
const liquidFlaskGeo = (() => {
	let g: THREE.LatheGeometry | null = null;
	return () => g ?? (g = new THREE.LatheGeometry([[0, 0.004], [0.088, 0.004], [0.094, 0.03], [0.06, 0.09], [0, 0.09]].map(([x, y]) => new THREE.Vector2(x, y)), 32));
})();

export const Flask: React.FC<{p: [number, number, number]; c: string; s?: number}> = ({p, c, s = 1}) => {
	const gm = useMemo(glassMat, []);
	return (
		<group position={p} scale={s}>
			<mesh geometry={liquidFlaskGeo()} castShadow><meshStandardMaterial color={c} emissive={c} emissiveIntensity={0.35} roughness={0.2} transparent opacity={0.85} /></mesh>
			<mesh geometry={flaskGeo()} material={gm} />
		</group>
	);
};
export const Beaker: React.FC<{p: [number, number, number]; c: string; s?: number; fill?: number}> = ({p, c, s = 1, fill = 0.5}) => {
	const gm = useMemo(glassMat, []);
	return (
		<group position={p} scale={s}>
			<mesh position={[0, 0.07 * fill, 0]} castShadow><cylinderGeometry args={[0.052, 0.052, 0.14 * fill, 24]} /><meshStandardMaterial color={c} emissive={c} emissiveIntensity={0.3} transparent opacity={0.85} roughness={0.2} /></mesh>
			<mesh position={[0, 0.075, 0]} material={gm}><cylinderGeometry args={[0.056, 0.056, 0.15, 24, 1, true]} /></mesh>
		</group>
	);
};
const TubeRack: React.FC<{p: [number, number, number]}> = ({p}) => {
	const cols = ['#57e03a', '#3aa0e0', '#e0c23a', '#e0573a', '#a83ae0', '#57e03a'];
	return (
		<group position={p}>
			<Box p={[0, 0.05, 0]} s={[0.36, 0.02, 0.1]} c="#a87b4f" />
			<Box p={[0, 0.005, 0]} s={[0.36, 0.01, 0.1]} c="#a87b4f" />
			{cols.map((c, i) => (
				<group key={i} position={[-0.15 + i * 0.06, 0.07, 0]}>
					<mesh position={[0, 0.0, 0]}><cylinderGeometry args={[0.012, 0.012, 0.09, 12]} /><meshStandardMaterial color={c} emissive={c} emissiveIntensity={0.4} /></mesh>
					<mesh position={[0, 0.03, 0]}><cylinderGeometry args={[0.014, 0.014, 0.17, 12, 1, true]} /><meshStandardMaterial color="#e6f6ff" transparent opacity={0.3} /></mesh>
				</group>
			))}
		</group>
	);
};
const Microscope: React.FC<{p: [number, number, number]; r?: number}> = ({p, r = 0}) => (
	<group position={p} rotation={[0, r, 0]}>
		<Box p={[0, 0.015, 0]} s={[0.2, 0.03, 0.26]} c="#222" rough={0.4} />
		<Box p={[0, 0.16, -0.08]} s={[0.05, 0.3, 0.05]} c="#e8e8e0" rough={0.3} />
		<mesh position={[0, 0.3, 0.0]} rotation={[0.5, 0, 0]} castShadow><cylinderGeometry args={[0.03, 0.035, 0.22, 16]} /><meshStandardMaterial color="#222" roughness={0.3} metalness={0.4} /></mesh>
		<Box p={[0, 0.13, 0.02]} s={[0.14, 0.015, 0.14]} c="#222" />
	</group>
);
const Books: React.FC<{p: [number, number, number]; r?: number; n?: number; seed?: number}> = ({p, r = 0, n = 4, seed = 1}) => {
	const rr = rng(seed);
	const cols = ['#7a2b23', '#23477a', '#2f6b3a', '#a8782c', '#5b2a6b'];
	let y = 0;
	return (
		<group position={p} rotation={[0, r, 0]}>
			{Array.from({length: n}).map((_, i) => {
				const h = 0.04 + rr() * 0.03; const yy = y + h / 2; y += h;
				return <Box key={i} p={[rr() * 0.03, yy, rr() * 0.03]} s={[0.26 + rr() * 0.06, h, 0.19]} c={cols[i % cols.length]} rough={0.8} />;
			})}
		</group>
	);
};
const Bottle: React.FC<{p: [number, number, number]; c: string; h?: number}> = ({p, c, h = 0.24}) => (
	<group position={p}>
		<mesh position={[0, h / 2, 0]} castShadow><cylinderGeometry args={[0.05, 0.05, h, 16]} /><meshStandardMaterial color={c} roughness={0.15} transparent opacity={0.9} /></mesh>
		<mesh position={[0, h + 0.03, 0]}><cylinderGeometry args={[0.02, 0.03, 0.06, 12]} /><meshStandardMaterial color={c} roughness={0.15} /></mesh>
		<Box p={[0, h * 0.55, 0.051]} s={[0.06, 0.07, 0.002]} c="#f2ead2" cast={false} />
	</group>
);

const Shaft: React.FC<{p: [number, number, number]; rot: [number, number, number]; w: number; len: number; op?: number; color?: string}> = ({p, rot, w, len, op = 0.18, color}) => {
	const map = color ? gradTex('sh' + color, color) : shaftTex();
	return (
		<mesh position={p} rotation={rot}>
			<planeGeometry args={[w, len]} />
			<meshBasicMaterial map={map} transparent opacity={op} blending={THREE.AdditiveBlending} depthWrite={false} side={THREE.DoubleSide} />
		</mesh>
	);
};

const Dust: React.FC<{f: number; box: [number, number, number, number, number, number]; n?: number; color?: string}> = ({f, box, n = 90, color = '#ffe6b0'}) => {
	const geo = useMemo(() => {
		const r = rng(77); const pos = new Float32Array(n * 3);
		for (let i = 0; i < n; i++) { pos[i * 3] = box[0] + r() * (box[3] - box[0]); pos[i * 3 + 1] = box[1] + r() * (box[4] - box[1]); pos[i * 3 + 2] = box[2] + r() * (box[5] - box[2]); }
		const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); return g;
	}, []);
	return <points geometry={geo} position={[Math.sin(f * 0.01) * 0.1, Math.sin(f * 0.013) * 0.08, 0]}><pointsMaterial color={color} size={0.008} transparent opacity={0.5} blending={THREE.AdditiveBlending} depthWrite={false} /></points>;
};

// ======================= LABORATORIO =======================
export type Mood = 'day' | 'morning' | 'sad' | 'sick' | 'hero';
const LAB_LIGHT: Record<Mood, {sun: string; sunI: number; amb: string; ambI: number; hemiSky: string; shaftOp: number; win: number}> = {
	day: {sun: '#ffc985', sunI: 2.6, amb: '#ffe6c8', ambI: 0.35, hemiSky: '#fff0d8', shaftOp: 0.16, win: 1.4},
	morning: {sun: '#ffb2a0', sunI: 2.2, amb: '#ffd8d0', ambI: 0.3, hemiSky: '#ffe0e8', shaftOp: 0.2, win: 1.5},
	sad: {sun: '#9fb4ff', sunI: 1.0, amb: '#a8b8e0', ambI: 0.35, hemiSky: '#c0ccff', shaftOp: 0.05, win: 0.5},
	sick: {sun: '#d8f0a8', sunI: 1.6, amb: '#d8ecc0', ambI: 0.35, hemiSky: '#e6ffd0', shaftOp: 0.1, win: 0.9},
	hero: {sun: '#ffd27a', sunI: 3.2, amb: '#ffe0b0', ambI: 0.4, hemiSky: '#fff0d0', shaftOp: 0.26, win: 1.8},
};

export const Lab: React.FC<{f: number; mood?: Mood}> = ({f, mood = 'day'}) => {
	const L = LAB_LIGHT[mood];
	const tile = tileTex();
	const wall = plasterTex('labwall', '#c7cdb5', '#5f7364');
	const blinds = blindsTex();
	const drawers = drawerTex();
	const winX = [-2.3, 1.7];
	return (
		<group>
			<color attach="background" args={['#1a140f']} />
			<fog attach="fog" args={['#2a2018', 9, 26]} />
			<ambientLight intensity={L.ambI} color={L.amb} />
			<hemisphereLight args={[L.hemiSky, '#5a4632', 0.8]} />
			<directionalLight position={[-1.5, 7, -10]} intensity={L.sunI} color={L.sun} castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-7} shadow-camera-right={7} shadow-camera-top={7} shadow-camera-bottom={-7} shadow-bias={-0.0004} />
			<pointLight position={[0.5, 2.8, 2.5]} intensity={18} distance={12} decay={1.2} color="#ffe2b8" />
			<pointLight position={[-1, 2.6, -3]} intensity={10} distance={8} decay={1.2} color="#fff0d8" />
			{/* piso */}
			<mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -1]} receiveShadow><planeGeometry args={[9.2, 12]} /><meshStandardMaterial map={tile} roughness={0.45} metalness={0.05} /></mesh>
			{/* paredes */}
			<mesh position={[0, 1.8, -6]} receiveShadow><planeGeometry args={[9.2, 3.6]} /><meshStandardMaterial map={wall} roughness={0.9} /></mesh>
			<mesh position={[-4.6, 1.8, -1]} rotation={[0, Math.PI / 2, 0]} receiveShadow><planeGeometry args={[12, 3.6]} /><meshStandardMaterial map={wall} roughness={0.9} /></mesh>
			<mesh position={[4.6, 1.8, -1]} rotation={[0, -Math.PI / 2, 0]} receiveShadow><planeGeometry args={[12, 3.6]} /><meshStandardMaterial map={wall} roughness={0.9} /></mesh>
			<mesh position={[0, 3.6, -1]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[9.2, 12]} /><meshStandardMaterial color="#d8d2c2" roughness={1} /></mesh>
			{/* lámparas fluorescentes */}
			{[-2, 2].map((x) => [-4, -1.2].map((z) => <Box key={`${x}${z}`} p={[x, 3.55, z]} s={[0.35, 0.06, 1.4]} c="#fffaf0" emissive="#fff4dc" ei={1.2} cast={false} />))}
			{/* ventanas con persianas iluminadas */}
			{winX.map((x) => (
				<group key={x} position={[x, 2.05, -5.98]}>
					<mesh><planeGeometry args={[1.6, 1.7]} /><meshStandardMaterial map={blinds} emissive="#ffffff" emissiveMap={blinds} emissiveIntensity={L.win} /></mesh>
					<Box p={[0, 0.88, 0.04]} s={[1.76, 0.08, 0.1]} c="#4a3320" />
					<Box p={[0, -0.88, 0.07]} s={[1.86, 0.08, 0.18]} c="#4a3320" />
					<Box p={[-0.84, 0, 0.04]} s={[0.08, 1.8, 0.1]} c="#4a3320" />
					<Box p={[0.84, 0, 0.04]} s={[0.08, 1.8, 0.1]} c="#4a3320" />
					<Shaft p={[0.3, -1.0, 2.2]} rot={[-1.05, 0.12, 0]} w={1.5} len={5} op={L.shaftOp} />
				</group>
			))}
			<Dust f={f} box={[-3.5, 0.5, -5.5, 3, 3, -0.5]} />
			<LabLife f={f} />
			{/* mostrador del fondo */}
			<group position={[0, 0, -5.6]}>
				<mesh position={[0, 0.45, 0]} castShadow receiveShadow><boxGeometry args={[8.6, 0.9, 0.7]} /><meshStandardMaterial map={drawers} roughness={0.7} /></mesh>
				<Box p={[0, 0.93, 0.02]} s={[8.8, 0.06, 0.78]} c="#2a2d31" rough={0.35} />
				<Flask p={[-3.4, 0.96, 0.1]} c="#3aa0e0" s={1.3} />
				<Flask p={[-1.2, 0.96, 0.05]} c="#e0c23a" />
				<Beaker p={[-0.9, 0.96, 0.15]} c="#57e03a" fill={0.6} />
				<TubeRack p={[0.3, 0.96, 0.1]} />
				<Microscope p={[2.6, 0.96, 0.05]} r={-0.4} />
				<Books p={[3.7, 0.96, 0.05]} r={0.2} n={5} seed={3} />
				<Beaker p={[1.3, 0.96, 0.18]} c="#e0573a" fill={0.4} s={1.2} />
				<Flask p={[-2.6, 0.96, 0.2]} c="#a83ae0" s={0.9} />
			</group>
			{/* estante izquierdo con frascos */}
			{[1.55, 2.2].map((y, k) => (
				<group key={y}>
					<Box p={[-4.4, y, -3.2]} s={[0.36, 0.04, 3.6]} c="#6b4429" />
					{Array.from({length: 9}).map((_, i) => <Bottle key={i} p={[-4.4, y + 0.02, -4.7 + i * 0.36]} c={['#7a4a12', '#2d5a2a', '#7a4a12', '#1c3b6b', '#7a4a12'][(i + k) % 5]} h={0.18 + ((i * 7 + k) % 4) * 0.04} />)}
				</group>
			))}
			<group position={[-4.15, 0, -3.4]} rotation={[0, Math.PI / 2, 0]}>
				<mesh position={[0, 0.45, 0]} castShadow receiveShadow><boxGeometry args={[3.2, 0.9, 0.7]} /><meshStandardMaterial map={drawers} /></mesh>
				<Box p={[0, 0.93, 0]} s={[3.3, 0.06, 0.76]} c="#2a2d31" rough={0.35} />
				<Books p={[-0.8, 0.96, 0]} n={3} seed={8} />
				<Flask p={[0.6, 0.96, 0]} c="#57e03a" s={1.2} />
			</group>
			{/* pared derecha: póster, tabla periódica, reloj, puerta */}
			<mesh position={[4.58, 1.9, -4.2]} rotation={[0, -Math.PI / 2, 0]}><planeGeometry args={[0.9, 1.26]} /><meshStandardMaterial map={posterTex()} roughness={0.9} /></mesh>
			<mesh position={[4.58, 2.1, -2.3]} rotation={[0, -Math.PI / 2, 0]}><planeGeometry args={[1.5, 1.0]} /><meshStandardMaterial map={periodicTex()} roughness={0.9} /></mesh>
			<group position={[4.56, 2.75, -0.6]} rotation={[0, -Math.PI / 2, 0]}>
				<mesh><circleGeometry args={[0.26, 32]} /><meshStandardMaterial color="#f8f4ea" /></mesh>
				<mesh position={[0, 0, -0.01]}><circleGeometry args={[0.29, 32]} /><meshStandardMaterial color="#222" /></mesh>
				<Box p={[0, 0.08, 0.01]} s={[0.025, 0.17, 0.01]} c="#222" cast={false} />
				<Box p={[0.1, 0, 0.012]} s={[0.2, 0.02, 0.01]} c="#222" cast={false} />
			</group>
			{/* isla central derecha */}
			<group position={[2.9, 0, -2.6]}>
				<mesh position={[0, 0.45, 0]} castShadow receiveShadow><boxGeometry args={[1.1, 0.9, 2.4]} /><meshStandardMaterial map={drawers} /></mesh>
				<Box p={[0, 0.93, 0]} s={[1.2, 0.06, 2.5]} c="#2a2d31" rough={0.35} />
				<Beaker p={[-0.2, 0.96, -0.6]} c="#3aa0e0" fill={0.7} s={1.2} />
				<Flask p={[0.1, 0.96, 0.4]} c="#e0573a" s={1.1} />
				<Books p={[0.1, 0.96, -0.1]} n={2} seed={12} r={0.5} />
			</group>
			{/* taburetes */}
			{[[2.1, -3.2], [2.1, -1.9]].map(([x, z], i) => (
				<group key={i} position={[x, 0, z]}>
					<mesh position={[0, 0.62, 0]} castShadow><cylinderGeometry args={[0.18, 0.18, 0.05, 20]} /><meshStandardMaterial color="#3b3b3b" roughness={0.5} /></mesh>
					<mesh position={[0, 0.31, 0]} castShadow><cylinderGeometry args={[0.025, 0.025, 0.62, 8]} /><meshStandardMaterial color="#888" metalness={0.6} roughness={0.3} /></mesh>
				</group>
			))}
		</group>
	);
};


// ---------- vida del laboratorio: cosas que se mueven todo el tiempo ----------
const graphTex = () => canvasTex('graph', 512, 256, (g, w, h) => {
	g.fillStyle = '#06210f'; g.fillRect(0, 0, w, h);
	g.strokeStyle = 'rgba(80,255,140,0.18)'; g.lineWidth = 1;
	for (let x = 0; x < w; x += 32) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); }
	for (let y = 0; y < h; y += 32) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
	g.strokeStyle = '#5dff8f'; g.lineWidth = 5; g.beginPath();
	for (let x = 0; x <= w; x += 4) { const t = x / w * Math.PI * 4; const y = h / 2 + Math.sin(t) * 40 + (Math.abs(((x + 60) % 256) - 128) < 6 ? -70 : 0); x ? g.lineTo(x, y) : g.moveTo(x, y); }
	g.stroke();
}, [1, 1]);
const Bubbles: React.FC<{f: number; p: [number, number, number]; c: string; n?: number; hgt?: number; r?: number}> = ({f, p, c, n = 7, hgt = 0.16, r = 0.035}) => (
	<group position={p}>{Array.from({length: n}).map((_, i) => {
		const t = ((f * 0.022 + i / n) % 1);
		return <mesh key={i} position={[Math.sin(i * 2.3 + f * 0.1) * r, 0.02 + t * hgt, Math.cos(i * 1.7) * r]} scale={0.5 + 0.5 * Math.sin(t * Math.PI)}><sphereGeometry args={[0.008 + (i % 3) * 0.003, 8, 6]} /><meshStandardMaterial color="#fff" emissive={c} emissiveIntensity={0.6} transparent opacity={0.8} /></mesh>;
	})}</group>
);
const Steam3D: React.FC<{f: number; p: [number, number, number]}> = ({f, p}) => (
	<group position={p}>{Array.from({length: 6}).map((_, i) => {
		const t = ((f * 0.012 + i / 6) % 1);
		return <mesh key={i} position={[Math.sin(t * 6 + i) * 0.03, t * 0.5, 0]} scale={0.04 + t * 0.09}><sphereGeometry args={[1, 10, 8]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.22 * (1 - t)} depthWrite={false} /></mesh>;
	})}</group>
);
export const LabLife: React.FC<{f: number}> = ({f}) => {
	const gt = graphTex();
	gt.wrapS = THREE.RepeatWrapping;
	gt.offset.x = f * 0.006;
	return (
		<group>
			{/* burbujas en los frascos del fondo */}
			<Bubbles f={f} p={[-0.9, 0.96, -5.45]} c="#57e03a" />
			<Bubbles f={f + 11} p={[1.3, 0.96, -5.42]} c="#e0573a" hgt={0.12} />
			<Bubbles f={f + 23} p={[-3.4, 0.96, -5.5]} c="#3aa0e0" n={5} />
			<Bubbles f={f + 5} p={[2.7, 0.96, -3.2]} c="#3aa0e0" />
			<Steam3D f={f} p={[-3.4, 1.25, -5.5]} />
			<Steam3D f={f + 40} p={[2.95, 1.25, -2.2]} />
			{/* mechero encendido */}
			<group position={[-2.0, 0.96, -5.45]}>
				<mesh position={[0, 0.06, 0]}><cylinderGeometry args={[0.025, 0.04, 0.12, 12]} /><meshStandardMaterial color="#555" metalness={0.6} roughness={0.3} /></mesh>
				<mesh position={[0, 0.17 + Math.sin(f * 0.9) * 0.006, 0]} scale={[1, 1 + Math.sin(f * 1.3) * 0.15, 1]}><coneGeometry args={[0.022, 0.11, 10]} /><meshBasicMaterial color="#5aa8ff" transparent opacity={0.85} /></mesh>
				<pointLight position={[0, 0.22, 0.05]} intensity={0.8 + Math.sin(f * 1.7) * 0.2} distance={1.2} color="#7fb8ff" />
			</group>
			{/* monitor con gráfica en movimiento */}
			<group position={[0.8, 0.96, -5.5]}>
				<mesh position={[0, 0.05, 0]}><boxGeometry args={[0.18, 0.1, 0.12]} /><meshStandardMaterial color="#2a2a2a" /></mesh>
				<mesh position={[0, 0.3, 0]} castShadow><boxGeometry args={[0.62, 0.42, 0.05]} /><meshStandardMaterial color="#d9d4c5" roughness={0.6} /></mesh>
				<mesh position={[0, 0.3, 0.027]}><planeGeometry args={[0.54, 0.34]} /><meshBasicMaterial map={gt} toneMapped={false} /></mesh>
			</group>
			{/* máquina con luces que parpadean */}
			<group position={[3.2, 0.96, -5.4]}>
				<mesh position={[0, 0.17, 0]} castShadow><boxGeometry args={[0.5, 0.34, 0.4]} /><meshStandardMaterial color="#e8e6e0" roughness={0.4} /></mesh>
				{[0, 1, 2, 3].map((i) => <mesh key={i} position={[-0.16 + i * 0.1, 0.25, 0.201]}><circleGeometry args={[0.018, 12]} /><meshBasicMaterial color={(Math.floor(f / (6 + i * 3)) + i) % 2 ? ['#ff3b3b', '#3bff6b', '#ffd23b', '#3bb8ff'][i] : '#333'} toneMapped={false} /></mesh>)}
				<mesh position={[0, 0.12, 0.201]}><planeGeometry args={[0.3, 0.08]} /><meshBasicMaterial color="#163b1f" /></mesh>
			</group>
			{/* ventilador de techo girando */}
			<group position={[0, 3.3, -2.6]}>
				<mesh position={[0, 0.15, 0]}><cylinderGeometry args={[0.015, 0.015, 0.3, 6]} /><meshStandardMaterial color="#333" /></mesh>
				<mesh><cylinderGeometry args={[0.1, 0.12, 0.1, 16]} /><meshStandardMaterial color="#444" metalness={0.5} roughness={0.4} /></mesh>
				<group rotation={[0, f * 0.35, 0]}>{[0, 1, 2, 3].map((i) => <mesh key={i} rotation={[0, (i * Math.PI) / 2, 0.08]} position={[Math.cos((i * Math.PI) / 2) * 0.45, -0.02, -Math.sin((i * Math.PI) / 2) * 0.45]} castShadow><boxGeometry args={[0.75, 0.015, 0.16]} /><meshStandardMaterial color="#8a5a36" /></mesh>)}</group>
			</group>
			{/* planta en la esquina */}
			<group position={[-3.9, 0, -5.2]}>
				<mesh position={[0, 0.22, 0]} castShadow><cylinderGeometry args={[0.2, 0.15, 0.44, 16]} /><meshStandardMaterial color="#c4643a" roughness={0.8} /></mesh>
				{Array.from({length: 9}).map((_, i) => <mesh key={i} position={[Math.cos(i * 2.4) * 0.16, 0.6 + (i % 3) * 0.18, Math.sin(i * 2.4) * 0.16]} rotation={[Math.sin(f * 0.05 + i) * 0.05, i, 0.5]} castShadow><sphereGeometry args={[0.16, 10, 8]} /><meshStandardMaterial color={i % 2 ? '#3f9b45' : '#2f7d36'} roughness={0.7} /></mesh>)}
			</group>
			{/* extintor y lavabo */}
			<group position={[4.4, 0, -5.3]}>
				<mesh position={[0, 0.3, 0]} castShadow><cylinderGeometry args={[0.09, 0.09, 0.5, 16]} /><meshStandardMaterial color="#d62828" roughness={0.35} /></mesh>
				<mesh position={[0, 0.6, 0]}><cylinderGeometry args={[0.03, 0.05, 0.1, 8]} /><meshStandardMaterial color="#222" /></mesh>
			</group>
			{/* reloj con manecillas que se mueven */}
			<group position={[4.54, 2.75, -0.6]} rotation={[0, -Math.PI / 2, 0]}>
				<mesh position={[0, 0, 0.02]} rotation={[0, 0, -f * 0.1]}><boxGeometry args={[0.008, 0.22, 0.004]} /><meshBasicMaterial color="#d62828" /></mesh>
			</group>
		</group>
	);
};

// ======================= AULA (anfiteatro) =======================
export const Aula: React.FC<{f: number; board?: 'v1' | 'v2'; warm?: number}> = ({f, board = 'v1', warm = 1}) => {
	const floor = woodTex('aulafloor', '#8a5a36', '#3d2415', 10);
	const panel = woodTex('aulapanel', '#6b4429', '#2e1a0c', 10, true);
	const wall = plasterTex('aulawall', '#d8c9a8', '#6b4429', 0.66);
	const rows = 8;
	return (
		<group>
			<color attach="background" args={['#120c08']} />
			<fog attach="fog" args={['#1d140c', 10, 30]} />
			<ambientLight intensity={0.35} color="#ffe2c0" />
			<hemisphereLight args={['#fff0d8', '#4a3420', 0.5]} />
			<directionalLight position={[-9, 8, -1]} intensity={2.6 * warm} color="#ffcf8a" castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-12} shadow-camera-right={12} shadow-camera-top={12} shadow-camera-bottom={-12} shadow-bias={-0.0004} />
			<pointLight position={[0, 4, 0]} intensity={40} distance={16} decay={1.2} color="#ffdcae" />
			<pointLight position={[0, 5, 7]} intensity={45} distance={16} decay={1.2} color="#ffdcae" />
			<pointLight position={[-4, 4, 4]} intensity={25} distance={12} decay={1.2} color="#ffe2b0" />
			<pointLight position={[4, 4, 4]} intensity={25} distance={12} decay={1.2} color="#ffe2b0" />
			{/* escenario y piso */}
			<mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 3]} receiveShadow><planeGeometry args={[14, 20]} /><meshStandardMaterial map={floor} roughness={0.55} /></mesh>
			<mesh position={[0, 3, -5.6]} receiveShadow><planeGeometry args={[14, 6]} /><meshStandardMaterial map={wall} roughness={0.9} /></mesh>
			<mesh position={[-7, 3, 3]} rotation={[0, Math.PI / 2, 0]} receiveShadow><planeGeometry args={[20, 8]} /><meshStandardMaterial map={panel} roughness={0.8} /></mesh>
			<mesh position={[7, 3, 3]} rotation={[0, -Math.PI / 2, 0]} receiveShadow><planeGeometry args={[20, 8]} /><meshStandardMaterial map={panel} roughness={0.8} /></mesh>
			<mesh position={[0, 7, 3]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[14, 20]} /><meshStandardMaterial color="#3b2616" roughness={1} /></mesh>
			{/* pizarra */}
			<group position={[0, 2.25, -5.55]}>
				<Box p={[0, 0, -0.02]} s={[6.5, 2.5, 0.06]} c="#5a3a20" />
				<mesh position={[0, 0, 0.02]}><planeGeometry args={[6.2, 2.3]} /><meshStandardMaterial map={chalkTex(board)} roughness={0.95} emissive="#ffffff" emissiveMap={chalkTex(board)} emissiveIntensity={0.12} /></mesh>
				<Box p={[0, -1.22, 0.1]} s={[6.2, 0.05, 0.16]} c="#5a3a20" />
			</group>
			{/* atril */}
			<group position={[2.6, 0, -3.4]} rotation={[0, -0.3, 0]}>
				<Box p={[0, 0.55, 0]} s={[0.7, 1.1, 0.5]} c="#5a3a20" />
				<Box p={[0, 1.15, 0.02]} s={[0.8, 0.06, 0.6]} c="#3d2615" />
			</group>
			{/* ventanas altas a la izquierda */}
			{[-3, 1, 5].map((z) => (
				<group key={z} position={[-6.96, 3.6, z]} rotation={[0, Math.PI / 2, 0]}>
					<mesh><planeGeometry args={[1.5, 3]} /><meshStandardMaterial color="#000" emissive="#ffe6b8" emissiveIntensity={1.6} /></mesh>
					<Box p={[0, 0, 0.03]} s={[0.07, 3, 0.06]} c="#3d2615" />
					<Box p={[0, 0.5, 0.03]} s={[1.5, 0.07, 0.06]} c="#3d2615" />
					<Shaft p={[0, -1.2, 2.6]} rot={[-0.9, 0, 0]} w={1.4} len={6} op={0.15} />
				</group>
			))}
			<Dust f={f} box={[-6, 0.5, -5, 5, 5, 8]} n={220} />
			<mesh position={[0, 4, 10.4]} rotation={[0, Math.PI, 0]}><planeGeometry args={[14, 8]} /><meshStandardMaterial map={panel} roughness={0.8} /></mesh>
			{/* gradas */}
			{Array.from({length: rows}).map((_, r) => {
				const z0 = 2.6 + r * 0.95, yt = 0.45 * (r + 1);
				return (
					<group key={r}>
						<mesh position={[0, yt / 2, z0 + 0.475]} receiveShadow castShadow><boxGeometry args={[12, yt, 0.95]} /><meshStandardMaterial map={floor} roughness={0.6} /></mesh>
						<Box p={[0, yt + 0.4, z0 + 0.2]} s={[11, 0.8, 0.3]} c="#6b4429" rough={0.6} />
						<Box p={[0, yt + 0.81, z0 + 0.22]} s={[11.1, 0.04, 0.42]} c="#8a5a36" rough={0.5} />
					</group>
				);
			})}
			{/* lámparas colgantes */}
			{[-3, 0, 3].map((x) => [0, 6].map((z) => (
				<group key={`${x}${z}`} position={[x, 5.6, z]}>
					<mesh position={[0, 0.8, 0]}><cylinderGeometry args={[0.01, 0.01, 1.6, 4]} /><meshStandardMaterial color="#222" /></mesh>
					<mesh><sphereGeometry args={[0.22, 20, 16]} /><meshStandardMaterial color="#fff" emissive="#ffe2a8" emissiveIntensity={2} /></mesh>
				</group>
			)))}
		</group>
	);
};
export const deskRow = (r: number) => ({z0: 2.6 + r * 0.95, yt: 0.45 * (r + 1)});

// ======================= ESCENARIO NOBEL =======================
const curtainGeo = (() => {
	let g: THREE.PlaneGeometry | null = null;
	return () => {
		if (g) return g;
		g = new THREE.PlaneGeometry(18, 9, 220, 6);
		const p = g.attributes.position as THREE.BufferAttribute;
		for (let i = 0; i < p.count; i++) { const x = p.getX(i); p.setZ(i, Math.sin(x * 4.2) * 0.12 + Math.sin(x * 9.1) * 0.03); }
		g.computeVertexNormals();
		return g;
	};
})();

export const Stage: React.FC<{f: number; spots?: number}> = ({f, spots = 1}) => {
	const floor = woodTex('stagefloor', '#5a3420', '#22120a', 14);
	const curtain = curtainTex();
	const sway = (k: number) => Math.sin(f * 0.02 + k) * 0.25 * spots;
	return (
		<group>
			<color attach="background" args={['#05040a']} />
			<fog attach="fog" args={['#07060f', 12, 32]} />
			<ambientLight intensity={0.25} color="#b8c4ff" />
			<hemisphereLight args={['#6070c0', '#201008', 0.35]} />
			<spotLight position={[0, 9, 5]} angle={0.28} penumbra={0.5} intensity={320} distance={30} decay={1.6} color="#fff1d0" castShadow />
			<pointLight position={[0, 3, 4]} intensity={8} distance={10} color="#ffd8a0" />
			<mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]} receiveShadow><planeGeometry args={[18, 14]} /><meshStandardMaterial map={floor} roughness={0.22} metalness={0.15} /></mesh>
			{/* telón */}
			<mesh geometry={curtainGeo()} position={[0, 4.5, -4]} receiveShadow><meshStandardMaterial map={curtain} roughness={0.75} color="#9aa8ff" /></mesh>
			{[-1, 1].map((s) => <mesh key={s} geometry={curtainGeo()} position={[s * 7.2, 4.5, -1]} scale={[0.25, 1, 1]} rotation={[0, s * -0.4, 0]}><meshStandardMaterial map={curtain} roughness={0.75} color="#b0b8ff" /></mesh>)}
			{/* marco dorado */}
			<Box p={[0, 8.2, -0.5]} s={[16, 1.4, 0.6]} c="#c9952a" metal={0.85} rough={0.3} />
			{[-1, 1].map((s) => <Box key={s} p={[s * 7.6, 4, -0.5]} s={[0.9, 9, 0.6]} c="#c9952a" metal={0.85} rough={0.3} />)}
			{/* medallón */}
			<mesh position={[0, 4.6, -3.7]}><circleGeometry args={[1.5, 64]} /><meshStandardMaterial map={bannerTex()} transparent emissive="#ffffff" emissiveMap={bannerTex()} emissiveIntensity={0.25} metalness={0.5} roughness={0.35} /></mesh>
			{/* conos de luz */}
			{[[-3.5, 0], [3.5, 2], [0, 4]].map(([x, k], i) => (
				<group key={i} position={[x + sway(k), 8.5, 1.2]} rotation={[0, 0, (x / 3.5) * -0.28 + sway(k) * 0.1]}>
					<mesh position={[0, -4.2, 0]}><coneGeometry args={[1.6, 8.4, 40, 1, true]} /><meshBasicMaterial map={gradTex('cone', 'rgba(255,240,200,0.9)')} transparent opacity={0.2 * spots} blending={THREE.AdditiveBlending} depthWrite={false} side={THREE.DoubleSide} /></mesh>
				</group>
			))}
			{/* charco de luz */}
			<mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 0.2]}><circleGeometry args={[1.6, 48]} /><meshBasicMaterial color="#ffeec8" transparent opacity={0.35} blending={THREE.AdditiveBlending} depthWrite={false} /></mesh>
			{/* candelabros */}
			{[-4, 4].map((x) => (
				<group key={x} position={[x, 7, 1]}>
					<mesh><sphereGeometry args={[0.5, 24, 16]} /><meshStandardMaterial color="#fff" emissive="#ffd890" emissiveIntensity={1.4} transparent opacity={0.9} /></mesh>
					<pointLight intensity={4} distance={6} color="#ffd890" />
				</group>
			))}
		</group>
	);
};

// ======================= confeti 3D =======================
export const Confetti3D: React.FC<{f: number; start: number; n?: number; area?: [number, number, number]}> = ({f, start, n = 260, area = [8, 8, 6]}) => {
	const data = useMemo(() => {
		const r = rng(5);
		const cols = ['#ffd23f', '#ff4d6d', '#3ddc97', '#4cc9f0', '#ffffff', '#f77f00'];
		return Array.from({length: n}).map(() => ({x: (r() - 0.5) * area[0], y0: area[1] + r() * 4, z: (r() - 0.5) * area[2] + 1, v: 0.025 + r() * 0.025, rs: r() * 0.2, c: cols[Math.floor(r() * cols.length)], ph: r() * 6}));
	}, [n]);
	if (f < start) return null;
	const t = f - start;
	return (
		<group>
			{data.map((d, i) => {
				const y = d.y0 - t * d.v * 3;
				if (y < -0.1) return null;
				return (
					<mesh key={i} position={[d.x + Math.sin(t * 0.08 + d.ph) * 0.3, y, d.z]} rotation={[t * d.rs + d.ph, t * d.rs * 1.3, d.ph]}>
						<planeGeometry args={[0.09, 0.05]} />
						<meshStandardMaterial color={d.c} side={THREE.DoubleSide} emissive={d.c} emissiveIntensity={0.25} roughness={0.4} metalness={0.3} />
					</mesh>
				);
			})}
		</group>
	);
};

// ======================= vaso 3D con bacterias =======================
const glassGeo = (() => {
	let g: THREE.LatheGeometry | null = null;
	return () => g ?? (g = new THREE.LatheGeometry([[0, 0], [0.034, 0], [0.036, 0.004], [0.036, 0.008], [0.044, 0.12], [0.046, 0.122]].map(([x, y]) => new THREE.Vector2(x, y)), 48));
})();

export const Glass3D: React.FC<{f: number; p: [number, number, number]; fill?: number; glow?: number; swirl?: number}> = ({f, p, fill = 0.8, glow = 1, swirl = 1}) => {
	const gm = useMemo(() => new THREE.MeshPhysicalMaterial({color: '#eaf8ff', transparent: true, opacity: 0.22, roughness: 0.02, clearcoat: 1, depthWrite: false, side: THREE.DoubleSide, specularIntensity: 1}), []);
	const h = 0.114 * fill;
	const bact = useMemo(() => {
		const r = rng(19);
		return Array.from({length: 26}).map(() => ({a: r() * 6.28, rr: 0.008 + r() * 0.026, y: r(), sp: 0.02 + r() * 0.04, rot: r() * 6}));
	}, []);
	const bub = useMemo(() => { const r = rng(4); return Array.from({length: 14}).map(() => ({a: r() * 6.28, rr: r() * 0.03, ph: r()})); }, []);
	return (
		<group position={p}>
			{fill > 0.02 && (
				<group>
					<mesh position={[0, 0.006 + h / 2, 0]}>
						<cylinderGeometry args={[0.034 + 0.008 * fill, 0.034, h, 40]} />
						<meshStandardMaterial color="#59e83a" emissive="#3fd020" emissiveIntensity={0.8 * glow} transparent opacity={0.88} roughness={0.15} />
					</mesh>
					<mesh position={[0, 0.006 + h, 0]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[0.034 + 0.008 * fill, 40]} /><meshStandardMaterial color="#b6ff8c" emissive="#6dff40" emissiveIntensity={0.6 * glow} /></mesh>
					{bact.map((b, i) => {
						const a = b.a + f * b.sp * swirl;
						const y = 0.012 + (b.y * (h - 0.016));
						return <mesh key={i} position={[Math.cos(a) * b.rr, y, Math.sin(a) * b.rr]} rotation={[b.rot, a, f * 0.1]}><capsuleGeometry args={[0.0022, 0.007, 4, 8]} /><meshStandardMaterial color="#1f6b10" emissive="#0a3a05" roughness={0.4} /></mesh>;
					})}
					{bub.map((b, i) => {
						const y = 0.01 + ((f * 0.0012 + b.ph * h) % Math.max(0.01, h - 0.01));
						return <mesh key={'b' + i} position={[Math.cos(b.a) * b.rr, y, Math.sin(b.a) * b.rr]}><sphereGeometry args={[0.0018, 8, 6]} /><meshStandardMaterial color="#eaffd8" emissive="#c8ffb0" emissiveIntensity={0.5} /></mesh>;
					})}
					<pointLight position={[0, 0.06, 0]} intensity={0.25 * glow} distance={0.8} color="#6dff40" />
				</group>
			)}
			<mesh geometry={glassGeo()} material={gm} />
			<mesh position={[0, 0.003, 0]}><cylinderGeometry args={[0.034, 0.034, 0.006, 40]} /><meshStandardMaterial color="#dff3ff" transparent opacity={0.5} roughness={0.05} /></mesh>
		</group>
	);
};
