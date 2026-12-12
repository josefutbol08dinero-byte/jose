import React from 'react';
import {AbsoluteFill, Easing, interpolate, useCurrentFrame} from 'remotion';
import timing from '../timing.json';
import {Shot} from './Shot';
import {Actor, Proj, V3, Svg, Finish} from './engine';
import {Lab, Aula, Stage, Glass3D, Confetti3D, deskRow, Mood} from './sets';
import {Character, Arm, INK} from './rig2';
import {Glass2D, TestTube2D, Paper2D, Pill, RollingPin, Eraser, Stamp, Bucket, Plate, SpeedLines, Shockwave, Flash, Steam, Sweat, RainCloud, Sparkle, FloatText, Label, Rays, Confetti2D, DustPuff, pop, ease, poseAt, valAt, lerp} from './fx2';
import {Stomach} from '../Stomach';
import {Bacterium} from '../lib';

const SC = timing.scenes;
// guion original de 12 frases (sin alargar): los índices del código siguen la numeración de 15 frases
const MAP: Record<number, number> = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 9: 8, 10: 9, 11: 10, 12: 11, 14: 12};
export const cue = (i: number, k: number) => Math.round(SC[MAP[i] - 1].words[k].s * 30);
export const LS = (i: number) => Math.round(SC[MAP[i] - 1].start * 30);
export const END = Math.ceil((timing.total + 0.35) * 30);
type SP = {dur: number; t0: number};

// ---------------- reparto ----------------
const DOC = {outfit: 'labcoat', base: '#e8973a', tie: '#2f5fb0', hair: 'messy', hairColor: '#5a3825', seed: 1} as const;
const OLD1 = {outfit: 'suit', base: '#7b2d26', shirt: '#f3ead8', tie: '#e0c23a', hair: 'grey', hairColor: '#e6e6e6', mustache: true, seed: 3, shoes: '#222'} as const;
const OLD2 = {outfit: 'suit', base: '#2d4a7a', shirt: '#eef2f8', tie: '#c0392b', hair: 'bald', glasses: true, headMirror: true, seed: 5, shoes: '#222'} as const;
const OLD3 = {outfit: 'suit', base: '#4f6b3a', shirt: '#f6f2e6', bowtie: true, hair: 'side', hairColor: '#9a9a9a', glasses: true, seed: 7, shoes: '#222'} as const;
const WIFE = {outfit: 'dress', base: '#8e4fc9', hair: 'bun', hairColor: '#6b3415', seed: 9, shoes: '#6b2040'} as const;
const COL = {outfit: 'labcoat', base: '#2f9e9e', tie: '#1d3557', hair: 'side', hairColor: '#1c1c1c', glasses: true, seed: 11} as const;
const CROWD_BASE = ['#c0392b', '#2d4a7a', '#4f6b3a', '#8e4fc9', '#d98e04', '#2f9e9e', '#7b2d26', '#3b3b5a'];
const HAIRS = ['messy', 'side', 'bald', 'grey', 'bun'] as const;
const HCOL = ['#3b2416', '#1c1c1c', '#222', '#d8d8d8', '#7a3b1d'];

const CROSS: Arm = [-26, -110];
const SHH: Arm = [160, 105];
const DRINK: Arm = [156, 100];
const SHRUG: Arm = [70, 80];
const BELLY: Arm = [-15, -75];
const UP: Arm = [168, -14];
const REST: Arm = [10, 6];

// ---------------- vaso en macro (planos 1, 14, 31) ----------------
const GP: V3 = [-0.35, 0.96, -5.3];
const GlassLights = () => (<><ambientLight intensity={0.7} color="#ffe8cc" /><directionalLight position={[-1, 3, -8]} intensity={2.5} color="#ffcf8f" /><pointLight position={[GP[0] + 0.3, 1.3, GP[2] + 0.6]} intensity={1.6} distance={3} color="#fff0dc" /></>);
const GlassMacro: React.FC<SP & {mode: 'intro' | 'pour' | 'outro'}> = ({dur, t0, mode}) => {
	const [x, , z] = GP;
	const cam = mode === 'intro'
		? [{f: 0, pos: [x + 0.16, 1.14, z + 0.7] as V3, tgt: [x, 1.02, z] as V3, fov: 34}, {f: dur, pos: [x + 0.03, 1.06, z + 0.32] as V3, tgt: [x, 1.025, z] as V3, fov: 34}]
		: mode === 'pour'
			? [{f: 0, pos: [x - 0.08, 1.1, z + 0.42] as V3, tgt: [x, 1.03, z] as V3, fov: 36}, {f: dur, pos: [x - 0.03, 1.08, z + 0.34] as V3, tgt: [x, 1.03, z] as V3, fov: 36}]
			: [{f: 0, pos: [x + 0.04, 1.08, z + 0.4] as V3, tgt: [x, 1.03, z] as V3, fov: 34}, {f: dur, pos: [x, 1.05, z + 0.11] as V3, tgt: [x, 1.03, z] as V3, fov: 26}];
	const fill = (f: number) => (mode === 'pour' ? ease(f, 3, dur - 3, 0.04, 0.82) : 0.8);
	const glow = (f: number) => (mode === 'intro' ? 1 + 0.6 * pop(f, cue(1, 6) - t0) : mode === 'outro' ? 1 + ease(f, dur - 18, dur, 0, 1.5) : 1);
	return (
		<Shot dur={dur} cam={cam} light="lit-lab" hand={0.25} keyLight={0}
			set={(f) => <Lab f={f} mood="day" />} bgStyle={() => ({filter: 'blur(9px) brightness(0.68) saturate(1.2)'})}
			fg3d={(f) => <><GlassLights /><mesh position={[x, 0.93, z]} receiveShadow><boxGeometry args={[1.4, 0.06, 0.8]} /><meshStandardMaterial color="#2a2d31" roughness={0.3} /></mesh><Glass3D f={f} p={GP} fill={fill(f)} glow={glow(f)} swirl={mode === 'pour' ? 3 : 1} /></>}
			over={(f, P) => {
				if (mode === 'pour') {
					const top = P([x, 1.09, z]);
					const k = ease(f, 0, 5, 0, 1);
					const sx = top.x - 260, sy = -60 + 300 * k;
					return <g>
						{f > 3 && f < dur - 2 && <path d={`M ${sx + 40} ${sy + 150} Q ${top.x - 40} ${sy + 200} ${top.x} ${top.y + 30}`} stroke="#6cf04a" strokeWidth={34} fill="none" strokeLinecap="round" filter="url(#glow)" />}
						<g transform={`translate(${sx} ${sy}) scale(2.4)`}><TestTube2D f={f} tilt={128} fill={ease(f, 3, dur - 3, 0.7, 0.05)} /></g>
						{f > 5 && [0, 1, 2, 3].map((i) => <circle key={i} cx={top.x + Math.sin(f * 0.6 + i) * 40} cy={top.y + 20 - ((f * 6 + i * 20) % 60)} r={8} fill="#c8ffb0" opacity={0.8} />)}
					</g>;
				}
				if (mode === 'intro') return <g><Sparkle x={P([x + 0.05, 1.12, z]).x} y={P([x + 0.05, 1.12, z]).y} f={f} at={cue(1, 6) - t0} s={1.3} /><Sparkle x={P([x - 0.05, 1.06, z]).x} y={P([x - 0.05, 1.06, z]).y} f={f} at={cue(1, 6) - t0 + 4} s={0.8} /></g>;
				return <rect x={0} y={0} width={1080} height={1920} fill="#9dff70" opacity={ease(f, dur - 10, dur, 0, 0.9)} />;
			}} vignette={0.6} warm={0.08} />
	);
};

// ---------------- 2. héroe con el vaso ----------------
const Hero1: React.FC<SP> = ({dur}) => (
	<Shot dur={dur} light="lit-lab" cam={[{f: 0, pos: [0.5, 0.55, 1.1], tgt: [0, 1.45, -1.3], fov: 56}, {f: dur, pos: [-0.45, 0.62, 0.85], tgt: [0, 1.5, -1.3], fov: 54}]}
		set={(f) => <Lab f={f} mood="hero" />}
		actors={(f) => [{id: 'd', at: [0, 0, -1.3], ...DOC, expr: f < 6 ? 'neutral' : 'determined', look: 0.4, armR: poseAt(f, [[0, [20, 10]], [8, [168, -22]], [dur, [170, -24]]]), armL: [14, 8], handR: <Glass2D f={f} fill={0.8} />,
			after: (s) => <g><Sparkle x={s.hand(1).x + 60 * s.s} y={s.hand(1).y - 160 * s.s} f={f} at={10} s={s.s * 1.6} /><Sparkle x={s.hand(1).x - 70 * s.s} y={s.hand(1).y - 60 * s.s} f={f} at={15} s={s.s * 1.1} /></g>}]} warm={0.1} />
);

// ---------------- 3–5. aula: médicos de los 80 ----------------
const OLDS = (f: number, extra: Partial<Actor> = {}, nod = false): Actor[] => {
	const n = (sd: number) => (nod ? Math.sin((f + sd) * 0.55) * 6 : 0);
	return [
		{id: 'o2', at: [-0.82, 0, -3.1], ...OLD2, expr: 'smug', armL: CROSS, armR: CROSS, headTilt: n(0), ...extra},
		{id: 'o3', at: [0.82, 0, -3.1], ...OLD3, expr: 'smug', armL: CROSS, armR: CROSS, headTilt: n(9), flip: true, ...extra},
		{id: 'o1', at: [0, 0, -3.4], ...OLD1, expr: 'smug', armL: CROSS, armR: CROSS, headTilt: n(4), ...extra},
	] as Actor[];
};
const AulaWide: React.FC<SP> = ({dur, t0}) => (
	<Shot dur={dur} light="lit-aula" cam={[{f: 0, pos: [0, 5.4, 2.2], tgt: [0, 1.4, -4.2], fov: 52}, {f: dur, pos: [0, 2.1, 1.3], tgt: [0, 1.45, -4], fov: 50}]}
		set={(f) => <Aula f={f} />} actors={(f) => OLDS(f)}
		over={(f) => <Label text="AÑOS 80" f={f} at={cue(2, 3) - t0} y={330} bg="#ff9ec7" />} warm={0.08} />
);
const AulaTruck: React.FC<SP> = ({dur, t0}) => (
	<Shot dur={dur} light="lit-aula" cam={[{f: 0, pos: [-1.3, 1.5, 1.1], tgt: [-0.2, 1.15, -3.2], fov: 42}, {f: dur, pos: [1.3, 1.5, 0.9], tgt: [0.2, 1.15, -3.2], fov: 42}]}
		set={(f) => <Aula f={f} />} actors={(f) => OLDS(f, {}, f > cue(2, 7) - t0)} warm={0.08} />
);
const AulaBoard: React.FC<SP> = ({dur, t0}) => {
	const hit = cue(2, 17) - t0;
	return (
		<Shot dur={dur} light="lit-aula" cam={[{f: 0, pos: [2.3, 1.5, -0.3], tgt: [0.2, 1.7, -5.5], fov: 49}, {f: dur, pos: [2.0, 1.55, -0.8], tgt: [0.3, 1.75, -5.5], fov: 47}]}
			set={(f) => <Aula f={f} />}
			actors={(f) => [{id: 'o1', at: [1.0, 0, -4.3], ...OLD1, flip: true, expr: f > hit ? 'determined' : 'smug', look: -0.6,
				armR: poseAt(f, [[0, [20, 10]], [6, [128, -12]], [hit - 2, [128, -12]], [hit + 1, [138, -18]], [hit + 5, [128, -12]], [dur, [128, -12]]]), armL: [14, 8]}]}
			over={(f) => <g>{f > hit && <FloatText f={f} at={hit} text="¡TAC!" x={420} y={560} size={70} rot={-10} life={20} />}</g>} warm={0.08} />
	);
};

// ---------------- 6. el joven entra con su idea ----------------
const YoungEnters: React.FC<SP> = ({dur, t0}) => {
	const bicho = cue(3, 11) - t0;
	return (
		<Shot dur={dur} light="lit-aula" cam={[{f: 0, pos: [0.5, 1.45, 1.3], tgt: [0.1, 1.1, -3.2], fov: 46}, {f: dur, pos: [0.1, 1.4, 0.9], tgt: [0.05, 1.12, -3.2], fov: 46}]}
			set={(f) => <Aula f={f} />}
			actors={(f) => {
				const x = ease(f, 0, 30, -2.6, -0.72, Easing.out(Easing.quad));
				return [
					{id: 'd', at: [x, 0, -3.0], ...DOC, walk: f < 30 ? f * 0.5 : 0, expr: 'happy', look: 0.5, armR: poseAt(f, [[0, [20, 10]], [30, [20, 10]], [38, [150, -36]], [dur, [150, -36]]]), armL: f < 30 ? [Math.sin(f * 0.5) * 25, 10] : [14, 8],
						handR: f > 32 ? <g transform="translate(14 -80) scale(1.05)"><Paper2D title="MI TEORÍA" doodle={pop(f, bicho)} f={f} /></g> : null},
					{id: 'o1', at: [0.25, 0, -3.45], ...OLD1, flip: true, expr: 'skeptic', armL: CROSS, armR: CROSS, look: -0.6},
					{id: 'o2', at: [0.95, 0, -3.75], ...OLD2, flip: true, expr: f > bicho ? 'shock' : 'skeptic', armL: CROSS, armR: CROSS, look: -0.6},
				] as Actor[];
			}} warm={0.08} />
	);
};

// ---------------- 7 y 26. gradas llenas ----------------
const crowd = (f: number, mood: 'laugh' | 'cheer'): {actors: Actor[]} => {
	const actors: Actor[] = [];
	for (let r = 0; r < 5; r++) {
		const {z0, yt} = deskRow(r);
		for (let i = 0; i < 8; i++) {
			const k = r * 8 + i;
			const x = -4.3 + i * 1.23 + (r % 2) * 0.4;
			const base = CROWD_BASE[k % CROWD_BASE.length];
			const jump = mood === 'cheer' ? Math.abs(Math.sin((f + k * 5) * 0.32)) * 60 : 0;
			actors.push({id: `c${k}`, at: [x, yt, z0 + 0.62], outfit: k % 3 === 0 ? 'labcoat' : 'suit', base, tie: CROWD_BASE[(k + 3) % 8], hair: HAIRS[k % 5], hairColor: HCOL[k % 5], glasses: k % 4 === 1, mustache: k % 6 === 2, seed: k + 20,
				expr: mood === 'laugh' ? 'laugh' : 'happy', tilt: mood === 'laugh' ? Math.sin((f + k * 3) * 0.8) * 7 : 0, jump, shadow: 0.25,
				armL: mood === 'cheer' ? [165, -10] : k % 2 ? [100, -10] : [-20, -80], armR: mood === 'cheer' ? [165, -10] : k % 2 ? [-15, -80] : [95, -5]} as Actor);
		}
	}
	return {actors};
};
const deskFronts = (P: Proj) => Array.from({length: 5}).map((_, r) => {
	const {z0, yt} = deskRow(r);
	const zf = z0 + 0.05;
	const a = P([-5.5, yt, zf]), b = P([5.5, yt, zf]), c = P([5.5, yt + 0.82, zf]), d = P([-5.5, yt + 0.82, zf]);
	const e = P([5.5, yt + 0.82, zf + 0.4]), g = P([-5.5, yt + 0.82, zf + 0.4]);
	return {z: a.z, node: (
		<g key={'desk' + r}>
			<polygon points={`${a.x},${a.y} ${b.x},${b.y} ${c.x},${c.y} ${d.x},${d.y}`} fill="#5d3a20" stroke={INK} strokeWidth={4} />
			<polygon points={`${d.x},${d.y} ${c.x},${c.y} ${e.x},${e.y} ${g.x},${g.y}`} fill="#8a5a36" />
			{Array.from({length: 11}).map((_, i) => { const p1 = P([-5 + i, yt + 0.06, zf]), p2 = P([-5 + i, yt + 0.76, zf]); return <line key={i} x1={p1.x} y1={p1.y} x2={p2.x} y2={p2.y} stroke="#3d2412" strokeWidth={4} />; })}
		</g>
	)};
});
const CrowdShot: React.FC<SP & {mood: 'laugh' | 'cheer'}> = ({dur, mood}) => (
	<Shot dur={dur} light="lit-aula" shake={(f) => (mood === 'laugh' ? 1.2 : 0.3)}
		cam={mood === 'laugh' ? [{f: 0, pos: [0, 1.7, -1.0], tgt: [0, 2.5, 7], fov: 64}, {f: dur, pos: [0, 1.75, -0.5], tgt: [0, 2.6, 7], fov: 60}] : [{f: 0, pos: [-1, 1.4, -1.3], tgt: [0, 2.8, 7], fov: 66}, {f: dur, pos: [1, 1.5, -1.0], tgt: [0, 2.6, 7], fov: 62}]}
		set={(f) => <><Aula f={f} />{mood === 'cheer' && <Confetti3D f={f} start={0} n={240} area={[10, 7, 6]} />}</>}
		actors={(f) => crowd(f, mood).actors} between={(f, P) => deskFronts(P)}
		over={(f) => mood === 'laugh' ? <g>{[0, 1, 2, 3, 4, 5].map((i) => <FloatText key={i} f={f} at={i * 5} text="JA" x={160 + i * 160} y={700 + (i % 2) * 140} size={110 + (i % 3) * 20} rot={-12 + i * 5} life={45} />)}</g> : <Confetti2D f={f} start={0} n={50} />} warm={0.08} />
);

// ---------------- 8–9. el escéptico ----------------
const Skeptic: React.FC<SP & {close: boolean}> = ({dur, t0, close}) => {
	const nada = cue(4, 10) - t0;
	const cam = close
		? [{f: 0, pos: [0, 1.53, -2.35] as V3, tgt: [0, 1.48, -3.4] as V3, fov: 36}, {f: nada, pos: [0, 1.53, -2.45] as V3, tgt: [0, 1.48, -3.4] as V3, fov: 34}, {f: nada + 4, pos: [0, 1.52, -2.55] as V3, tgt: [0, 1.5, -3.4] as V3, fov: 24}, {f: dur, pos: [0, 1.52, -2.6] as V3, tgt: [0, 1.5, -3.4] as V3, fov: 23}]
		: [{f: 0, pos: [0.25, 1.6, -1.6] as V3, tgt: [0, 1.42, -3.4] as V3, fov: 38}, {f: dur, pos: [0.05, 1.58, -1.95] as V3, tgt: [0, 1.45, -3.4] as V3, fov: 37}];
	return (
		<Shot dur={dur} light="lit-aula" cam={cam} shake={(f) => (close && f >= nada && f < nada + 8 ? 3 : 0)}
			set={(f) => <Aula f={f} />} bgStyle={() => ({filter: 'blur(5px)'})}
			actors={(f) => [{id: 'o1', at: [0, 0, -3.4], ...OLD1, talk: !close || f < nada + 6, expr: close && f >= nada ? 'smug' : 'skeptic', bob: 3,
				armR: close ? [80, 70] : poseAt(f, [[0, [15, 8]], [cue(4, 2) - t0, [15, 8]], [cue(4, 4) - t0, [80, 75]], [dur, [86, 70]]]), armL: close ? [70, 80] : [14, 8]}]}
			over={(f) => close ? <g>{f >= nada && <FloatText f={f} at={nada} text="¡NADA!" x={540} y={520} size={120} color="#ffe14d" life={30} />}</g>
				: <g><FloatText f={f} at={cue(4, 1) - t0} text="?" x={230} y={520} size={170} rot={-14} life={60} /><FloatText f={f} at={cue(4, 6) - t0} text="?" x={860} y={470} size={170} rot={12} life={40} /></g>} warm={0.06} />
	);
};

// ---------------- 10. sellos desde arriba ----------------
const Stamps: React.FC<SP> = ({dur, t0}) => {
	const hits = [cue(5, 1) - t0 + 3, cue(5, 5) - t0 + 3];
	const papers: {p: V3; title: string; st: string; rot: number}[] = [
		{p: [2.72, 0.965, -3.0], title: 'ESTUDIO', st: 'RECHAZADO', rot: -8},
		{p: [3.08, 0.965, -2.2], title: 'FONDOS', st: 'DENEGADO', rot: 7},
	];
	return (
		<Shot dur={dur} light="lit-lab" cam={[{f: 0, pos: [2.92, 2.5, -2.5], tgt: [2.9, 0.96, -2.62], fov: 52}, {f: dur, pos: [2.9, 2.3, -2.5], tgt: [2.9, 0.96, -2.62], fov: 52}]}
			shake={(f) => (hits.some((h) => f >= h && f < h + 6) ? 2.5 : 0)} hand={0.4}
			set={(f) => <Lab f={f} mood="day" />}
			over={(f, P) => <g>{papers.map((pp, i) => {
				const c = P(pp.p), e = P([pp.p[0] + 0.21, pp.p[1], pp.p[2]]);
				const s = Math.abs(e.x - c.x) / 168 * 1.0;
				const h = hits[i];
				const st = f >= h ? Math.min(1, pop(f, h, 14)) : 0;
				const sy = f < h - 8 ? -900 : f < h ? lerp(-900, 0, Easing.in(Easing.quad)((f - h + 8) / 8)) : f < h + 6 ? 0 : -900 * ease(f, h + 6, h + 14);
				return <g key={i}>
					<g transform={`translate(${c.x} ${c.y}) rotate(${pp.rot}) scale(${s})`}><Paper2D title={pp.title} stamp={st} stampText={pp.st} /></g>
					{f > h - 10 && f < h + 16 && <g transform={`translate(${c.x} ${c.y + sy * s}) rotate(${pp.rot - 18}) scale(${s * 1.2})`}><Stamp /></g>}
					<DustPuff f={f} at={h} x={c.x} y={c.y + 60 * s} s={s * 1.4} />
				</g>;
			})}</g>} warm={0.05} />
	);
};

// ---------------- 11. solo y bajo la lluvia ----------------
const Lonely: React.FC<SP> = ({dur, t0}) => (
	<Shot dur={dur} light="lit-sad" cam={[{f: 0, pos: [0, 1.45, 0.4], tgt: [0, 1.15, -1.3], fov: 44}, {f: dur, pos: [0.35, 2.7, 3.4], tgt: [0, 1.0, -1.3], fov: 46}]}
		set={(f) => <Lab f={f} mood="sad" />}
		actors={(f) => [{id: 'd', at: [0, 0, -1.3], ...DOC, expr: 'sad', headTilt: 9, tilt: 3, armL: [5, 4], armR: [5, 4], bob: 2, bobSpeed: 0.06,
			after: (s) => <RainCloud f={f} x={s.head.x} y={s.head.y - 280 * s.s} s={s.s * 0.95} at={cue(5, 9) - t0} />}]} warm={-0.12} vignette={0.7} />
);

// ---------------- 12. a escondidas, una mañana ----------------
const Sneak: React.FC<SP> = ({dur, t0}) => {
	const shh0 = cue(6, 4) - t0, wife = cue(6, 10) - t0;
	return (
		<Shot dur={dur} light="lit-morning" cam={[{f: 0, pos: [1.1, 1.45, 1.6], tgt: [0.4, 1.05, -1.4], fov: 45}, {f: dur, pos: [0.15, 1.42, 0.9], tgt: [0.1, 1.1, -1.4], fov: 44}]}
			set={(f) => <Lab f={f} mood="morning" />}
			actors={(f) => {
				const x = ease(f, 0, 28, 2.8, 0.1, Easing.out(Easing.quad));
				const look = f > shh0 ? Math.sign(Math.sin((f - shh0) * 0.2)) : -0.3;
				return [{id: 'd', at: [x, 0, -1.4], ...DOC, walk: f < 28 ? f * 0.48 : 0, flip: f < 28, look, expr: f > shh0 ? 'smug' : 'determined',
					armR: poseAt(f, [[0, REST], [shh0 - 4, REST], [shh0 + 3, SHH], [dur, SHH]]), armL: f < 28 ? [Math.sin(f * 0.48) * 25, 10] : [14, 8], headTilt: f > shh0 ? Math.sin(f * 0.2) * 4 : 0}] as Actor[];
			}}
			over={(f) => <g>
				<Label text="6:00 AM" f={f} at={2} y={190} bg="#ffe0d0" />
				{f >= wife && (
					<g transform={`translate(760 640) scale(${pop(f, wife)})`}>
						<circle cx={-210} cy={330} r={16} fill="#fff" stroke={INK} strokeWidth={6} />
						<circle cx={-165} cy={265} r={26} fill="#fff" stroke={INK} strokeWidth={6} />
						<ellipse cx={0} cy={0} rx={230} ry={210} fill="#fff" stroke={INK} strokeWidth={8} />
						<g transform="translate(0 165) scale(0.42)"><Character x={0} y={0} frame={f} {...WIFE} expr="happy" /></g>
						<path d="M -140 -140 L 140 140 M 140 -140 L -140 140" stroke="#e63946" strokeWidth={22} strokeLinecap="round" opacity={ease(f, wife + 6, wife + 10)} />
					</g>
				)}
			</g>} warm={0.06} />
	);
};

// ---------------- 13. la muestra del paciente ----------------
const Sample: React.FC<SP> = ({dur}) => (
	<Shot dur={dur} light="lit-morning" cam={[{f: 0, pos: [0.5, 1.5, -2.2], tgt: [-0.3, 1.65, -4.6], fov: 48}, {f: dur, pos: [0.2, 1.6, -2.6], tgt: [-0.3, 1.7, -4.6], fov: 46}]}
		set={(f) => <Lab f={f} mood="morning" />}
		actors={(f) => [{id: 'd', at: [-0.3, 0, -4.55], ...DOC, expr: 'determined', look: 0.7, headTilt: -4,
			armR: poseAt(f, [[0, [30, 10]], [8, [165, -32]], [dur, [168, -34]]]), armL: [14, 8], handR: f > 5 ? <TestTube2D f={f} tilt={8} label /> : null,
			after: (s) => <Sparkle x={s.hand(1).x + 40 * s.s} y={s.hand(1).y - 120 * s.s} f={f} at={10} s={s.s * 1.4} />}]} warm={0.06} />
);

// ---------------- 15. se la bebió (clímax) ----------------
const Drink: React.FC<SP> = ({dur, t0}) => {
	const gulp = cue(6, 28) - t0;
	return (
		<Shot dur={dur} light="lit-morning" shake={(f) => (f >= gulp && f < gulp + 12 ? 4 : 0)}
			cam={[{f: 0, pos: [0.45, 0.9, 0.6], tgt: [0, 1.45, -1.3], fov: 48}, {f: gulp, pos: [0.2, 1.05, 0.25], tgt: [0, 1.5, -1.3], fov: 46}, {f: gulp + 4, pos: [0.1, 1.25, 0.05], tgt: [0, 1.45, -1.3], fov: 42}, {f: dur, pos: [0.08, 1.28, 0.0], tgt: [0, 1.45, -1.3], fov: 42}]}
			set={(f) => <Lab f={f} mood="morning" />}
			actors={(f) => [{id: 'd', at: [0, 0, -1.3], ...DOC, expr: f >= gulp ? 'shock' : 'determined', headTilt: f >= gulp ? 0 : ease(f, 6, 14, 0, -9), squash: f >= gulp ? Math.max(0, 1 - (f - gulp) / 8) * 0.8 : 0,
				headTint: f >= gulp ? `rgb(${Math.round(lerp(220, 255, ease(f, gulp, gulp + 14)))},255,${Math.round(lerp(200, 255, ease(f, gulp, gulp + 14)))})` : undefined,
				armR: poseAt(f, [[0, [90, 40]], [8, DRINK], [gulp, DRINK], [gulp + 5, [60, 40]], [dur, [60, 40]]]), armL: f >= gulp ? [120, -20] : [14, 8],
				handR: <g transform={`rotate(${f >= gulp ? -20 : -108})`}><Glass2D f={f} fill={f >= gulp ? 0 : ease(f, 8, gulp, 0.8, 0.08)} /></g>,
				after: (s) => <g><Shockwave f={f} at={gulp} cx={s.mouth.x} cy={s.mouth.y} /></g>}]}
			over={(f, P) => {
				const m = P([0, 1.55, -1.3]);
				return <g>
					{f >= gulp && f < gulp + 14 && <SpeedLines f={f} cx={m.x} cy={m.y} op={interpolate(f - gulp, [0, 3, 14], [0, 1, 0])} color="#d8ffc0" />}
					<Flash f={f} at={gulp} color="#c8ff9a" len={7} />
					<FloatText f={f} at={gulp + 2} text="¡GLUP!" x={540} y={520} size={130} color="#7dff4f" rot={-6} life={28} />
				</g>;
			}} warm={0.05} />
	);
};

// ---------------- 16–17. nada... luego enfermo ----------------
const Shrug: React.FC<SP> = ({dur}) => (
	<Shot dur={dur} light="lit-lab" cam={[{f: 0, pos: [-0.7, 1.5, 1.4], tgt: [0, 1.1, -1.3], fov: 44}, {f: dur, pos: [-0.25, 1.45, 0.95], tgt: [0, 1.15, -1.3], fov: 44}]}
		set={(f) => <Lab f={f} mood="day" />}
		actors={(f) => [{id: 'd', at: [0, 0, -1.3], ...DOC, expr: 'skeptic', armL: poseAt(f, [[0, REST], [7, SHRUG], [dur, SHRUG]]), armR: poseAt(f, [[0, REST], [7, SHRUG], [dur, SHRUG]]), headTilt: Math.sin(f * 0.2) * 3}]}
		over={(f) => <Label text="DÍA 1" f={f} at={2} y={190} />} warm={0.06} />
);
const Sick: React.FC<SP> = ({dur}) => (
	<Shot dur={dur} light="lit-sick" cam={[{f: 0, pos: [2.0, 1.55, 1.3], tgt: [2.2, 1.05, -1.9], fov: 44}, {f: dur, pos: [2.15, 1.45, 0.9], tgt: [2.22, 1.08, -1.9], fov: 43}]}
		set={(f) => <Lab f={f} mood="sick" />}
		under={(f, P) => { const c = P([2.55 + ease(f, 20, 30, 0, 0.15), 0.965, -2.05]); const e = P([2.75, 0.965, -2.05]); return <g transform={`translate(${c.x} ${c.y})`}><Plate s={Math.abs(e.x - c.x) / 110 * 1.1} /></g>; }}
		actors={(f) => [{id: 'd', at: [1.95, 0, -1.65], ...DOC, expr: 'sick', headTint: '#d4efc2', tilt: 5 + Math.sin(f * 0.15) * 2, headTilt: 6, look: 0.8,
			armL: BELLY, armR: poseAt(f, [[0, BELLY], [16, BELLY], [22, [95, 0]], [30, [95, 0]], [36, BELLY], [dur, BELLY]]), bob: 1,
			after: (s) => <Sweat f={f} x={s.head.x} y={s.head.y - 60 * s.s} s={s.s} />}]}
		over={(f) => <Label text="DÍA 5" f={f} at={1} y={190} bg="#c8f0a8" />} warm={-0.04} />
);

// ---------------- 18–19. vómito y la esposa ----------------
const Vomit: React.FC<SP> = ({dur}) => (
	<Shot dur={dur} light="lit-sick" shake={(f) => ((f % 30) < 10 ? 1.2 : 0)} cam={[{f: 0, pos: [0.8, 1.3, 1.7], tgt: [0.25, 0.9, -1.3], fov: 44}, {f: dur, pos: [0.6, 1.2, 1.25], tgt: [0.25, 0.9, -1.3], fov: 44}]}
		set={(f) => <Lab f={f} mood="sick" />}
		between={(f, P) => { const b = P([0.62, 0, -1.15]), e = P([0.82, 0, -1.15]); return [{z: b.z, node: <g key="bk" transform={`translate(${b.x} ${b.y})`}><Bucket s={Math.abs(e.x - b.x) / 90 * 1.1} /></g>}]; }}
		actors={(f) => [{id: 'd', at: [0, 0, -1.3], ...DOC, expr: 'vomit', headTint: '#cfeec0', tilt: 24 + Math.sin(f * 0.3) * 3, headTilt: 12, armL: [40, 20], armR: [60, 30], bob: 0,
			after: (s) => {
				const heave = (f % 30) < 14;
				if (!heave) return null;
				const t = (f % 30) / 14;
				return <path d={`M ${s.mouth.x + 70 * s.s} ${s.mouth.y + 40 * s.s} Q ${s.mouth.x + 260 * s.s} ${s.mouth.y + 60 * s.s} ${s.mouth.x + 250 * s.s} ${s.y - 380 * s.s}`} stroke="#8cd94a" strokeWidth={46 * s.s * (1 - t * 0.5)} fill="none" strokeLinecap="round" opacity={0.95} />;
			}}]}
		over={(f) => <FloatText f={f} at={2} text="BLEH" x={780} y={600} size={100} color="#b6ff8c" rot={8} life={26} />} warm={-0.04} />
);
const Chase: React.FC<SP> = ({dur, t0}) => {
	const wifeIn = cue(8, 6) - t0;
	const run = (f: number) => (f > wifeIn + 4 ? ease(f, wifeIn + 4, dur, 0, 2.6, Easing.linear) : 0);
	return (
		<Shot dur={dur} light="lit-lab" shake={(f) => (f > wifeIn ? 1.5 : 0)}
			cam={[{f: 0, pos: [0, 1.5, 2.6], tgt: [0, 1.05, -1.5], fov: 46}, {f: wifeIn, pos: [-0.4, 1.5, 2.6], tgt: [-0.4, 1.05, -1.5], fov: 46}, {f: dur, pos: [1.6, 1.45, 2.4], tgt: [1.6, 1.05, -1.5], fov: 46}]}
			set={(f) => <Lab f={f} mood="day" />}
			actors={(f) => {
				const dx = run(f);
				const wx = f < wifeIn ? -5 : Math.max(lerp(-2.4, -1.2, ease(f, wifeIn, wifeIn + 8)), dx - 1.25);
				return [
					{id: 'd', at: [0.1 + dx, 0, -1.5], ...DOC, expr: f > wifeIn ? 'shock' : 'happy', look: f > wifeIn ? -1 : 0, walk: f > wifeIn + 4 ? f * 0.9 : 0, run: true,
						armL: f > wifeIn + 2 ? [160, -20] : [14, 8], armR: f > wifeIn + 2 ? [160, -20] : [14, 8], headTint: '#e8f6dc'},
					{id: 'w', at: [wx, 0, -1.3], ...WIFE, expr: 'furious', walk: f > wifeIn ? f * 0.9 : 0, run: true, armR: [170 + Math.sin(f * 0.8) * 12, -30], armL: [60, 20], handR: <RollingPin />,
						after: (s) => <Steam f={f} x={s.head.x} y={s.head.y - 140 * s.s} s={s.s * 1.3} />},
				] as Actor[];
			}}
			over={(f) => <FloatText f={f} at={wifeIn + 2} text="¡¿QUÉ HICISTE?!" x={540} y={420} size={86} color="#ff7a7a" rot={-4} life={40} />} warm={0.05} />
	);
};

// ---------------- 20–21. la cámara del endoscopio ----------------
const Endo: React.FC<SP> = ({dur}) => (
	<Shot dur={dur} light="lit-lab" cam={[{f: 0, pos: [0.0, 1.45, 2.0], tgt: [0.0, 1.15, -1.4], fov: 44}, {f: dur, pos: [0.1, 1.5, 1.5], tgt: [0.05, 1.2, -1.4], fov: 44}]}
		set={(f) => <Lab f={f} mood="day" />}
		actors={(f) => [
			{id: 'c', at: [-0.42, 0, -1.6], ...COL, expr: 'determined', armR: [100, -20], armL: [60, 40], look: 0.6},
			{id: 'd', at: [0.42, 0, -1.3], ...DOC, expr: 'vomit', headTilt: -8, armL: [40, -20], armR: [30, 10], bob: 2},
		] as Actor[]}
		over={(f, P) => {
			const h = P([-0.05, 1.15, -1.55]), m = P([0.42, 1.47, -1.3]);
			const k = ease(f, 0, 12, 0, 1);
			const mx = lerp(h.x, m.x, k), my = lerp(h.y, m.y, k);
			return <g>
				<path d={`M ${h.x} ${h.y} C ${h.x - 80} ${h.y + 300}, ${h.x - 200} ${h.y + 560}, ${h.x - 380} ${h.y + 600}`} stroke="#1c1c1c" strokeWidth={18} fill="none" strokeLinecap="round" />
				<path d={`M ${h.x} ${h.y} Q ${(h.x + mx) / 2} ${Math.min(h.y, my) - 80} ${mx} ${my}`} stroke="#1c1c1c" strokeWidth={18} fill="none" strokeLinecap="round" />
				<circle cx={h.x} cy={h.y} r={22} fill="#444" stroke={INK} strokeWidth={5} />
				<Label text="DÍA 10" f={f} at={1} y={190} bg="#ffd0d0" />
			</g>;
		}} warm={0.05} />
);
const EndoOverlay: React.FC<{f: number}> = ({f}) => (
	<AbsoluteFill style={{pointerEvents: 'none'}}>
		<AbsoluteFill style={{background: 'radial-gradient(circle at 50% 46%, rgba(0,0,0,0) 0, rgba(0,0,0,0) 480px, rgba(0,0,0,0.85) 545px, #000 600px)'}} />
		<div style={{position: 'absolute', top: 150, left: 90, fontFamily: 'Montserrat', fontWeight: 800, fontSize: 44, color: '#fff', display: 'flex', alignItems: 'center', gap: 16}}>
			<span style={{width: 30, height: 30, borderRadius: 15, background: '#ff2b2b', opacity: Math.floor(f / 12) % 2 ? 1 : 0.25, boxShadow: '0 0 20px #ff2b2b'}} />REC
		</div>
		<div style={{position: 'absolute', top: 150, right: 90, fontFamily: 'Montserrat', fontWeight: 800, fontSize: 40, color: '#fff', opacity: 0.85}}>DÍA 10</div>
		<div style={{position: 'absolute', bottom: 250, left: 0, width: 1080, textAlign: 'center', fontFamily: 'monospace', fontSize: 34, color: '#9effa0', opacity: 0.8}}>ENDOSCOPIA · 1984 · 00:{String(10 + Math.floor(f / 30)).padStart(2, '0')}:{String(f % 30).padStart(2, '0')}</div>
	</AbsoluteFill>
);
const StomachShot: React.FC<SP> = ({dur, t0}) => {
	const f = useCurrentFrame();
	const inflame = ease(f, cue(9, 8) - t0, cue(9, 8) - t0 + 15, 0, 1);
	const reveal = ease(f, cue(9, 9) - t0, cue(9, 13) - t0, 0.08, 1);
	return (
		<AbsoluteFill style={{background: '#000'}}>
			<Stomach dur={dur} speed={0.22} start={0.05} reveal={reveal} inflame={inflame} />
			<AbsoluteFill style={{background: `rgba(255,30,40,${0.12 * inflame * (0.6 + 0.4 * Math.sin(f * 0.3))})`, mixBlendMode: 'screen'}} />
			<EndoOverlay f={f} />
			<Finish vignette={0.4} />
		</AbsoluteFill>
	);
};

// ---------------- 22. tenía razón ----------------
const Right: React.FC<SP> = ({dur}) => (
	<Shot dur={dur} light="lit-lab" cam={[{f: 0, pos: [-1.3, 0.7, 0.3], tgt: [0, 1.35, -1.3], fov: 48}, {f: dur, pos: [1.3, 0.75, 0.2], tgt: [0, 1.4, -1.3], fov: 44}]}
		set={(f) => <Lab f={f} mood="hero" />}
		under={(f, P) => { const h = P([0, 1.5, -1.3]); return <Rays f={f} cx={h.x} cy={h.y} op={0.28} />; }}
		actors={(f) => [{id: 'd', at: [0, 0, -1.3], ...DOC, expr: 'smug', armL: CROSS, armR: CROSS, headTilt: -5,
			after: (s) => <g><Sparkle x={s.head.x - 200 * s.s} y={s.head.y - 100 * s.s} f={f} at={2} s={s.s * 1.5} /><Sparkle x={s.head.x + 210 * s.s} y={s.head.y - 160 * s.s} f={f} at={6} s={s.s * 1.2} /></g>}]} warm={0.12} />
);

// ---------------- 23–24. la bacteria con traje espacial ----------------
const Pylori: React.FC<SP & {part: 1 | 2}> = ({dur, t0, part}) => {
	const f = useCurrentFrame();
	const enter = part === 1 ? ease(f, 0, 16, 1, 0, Easing.out(Easing.back(1.4))) : 0;
	const helmet = part === 1 ? 0 : ease(f, cue(11, 12) - t0 - 2, cue(11, 12) - t0 + 8, 0, 1, Easing.out(Easing.back(1.8)));
	const acidStart = cue(11, 14) - t0;
	const zoom = part === 1 ? lerp(1.0, 1.08, f / dur) : lerp(1.05, 0.95, f / dur);
	const bx = 540 + enter * 760, by = 980 + Math.sin(f * 0.08) * 22;
	return (
		<AbsoluteFill style={{background: '#000'}}>
			<Stomach dur={dur} speed={0.04} start={part === 1 ? 0.42 : 0.47} reveal={0} sway={0.3} fov={70} />
			<AbsoluteFill style={{backdropFilter: 'blur(4px)', background: 'rgba(40,0,0,0.25)'}} />
			<Svg style={{transform: `scale(${zoom})`}}>
				<g transform={`translate(${bx} ${by})`}>
					<ellipse cx={0} cy={0} rx={320} ry={280} fill="#7dff4f" opacity={0.12} filter="url(#glow)" />
					<Bacterium f={f} s={2.5} mood={part === 2 && f > acidStart + 20 ? 'smug' : 'happy'} helmet={helmet} />
				</g>
				{part === 2 && f >= acidStart && Array.from({length: 10}).map((_, i) => {
					const t = f - acidStart - i * 5; if (t < 0) return null;
					const x0 = bx - 330 + i * 74;
					const hitY = by - Math.sqrt(Math.max(0, 375 * 375 - (x0 - bx) ** 2));
					let y = -80 + t * ((hitY + 80) / 13), x = x0, o = 1;
					if (t > 13) { const k = t - 13; x = x0 + (x0 < bx ? -1 : 1) * k * 13; y = hitY - k * 10 + k * k * 1.1; o = interpolate(k, [0, 18], [1, 0], {extrapolateRight: 'clamp'}); }
					return <g key={i} opacity={o}><path d="M 0 -26 Q 16 0 0 14 Q -16 0 0 -26 Z" transform={`translate(${x} ${y}) scale(1.7)`} fill="#d7f032" stroke={INK} strokeWidth={3} />
						{t > 13 && t < 23 && <text x={x0} y={hitY - 40 - (t - 13) * 3} fontFamily="Montserrat" fontWeight={900} fontSize={58} fill="#fff" stroke={INK} strokeWidth={8} paintOrder="stroke" textAnchor="middle">tss</text>}</g>;
				})}
				{part === 1 && <Label text="Helicobacter pylori" f={f} at={cue(11, 5) - t0} y={420} bg="#9dff70" size={58} />}
				{part === 2 && <Label text="ÁCIDO" f={f} at={acidStart} x={240} y={190} bg="#f0ff70" size={50} rot={-8} />}
			</Svg>
			<Finish vignette={0.7} />
		</AbsoluteFill>
	);
};

// ---------------- 25. se curó ----------------
const Cure: React.FC<SP> = ({dur, t0}) => {
	const pill = cue(12, 2) - t0, heal = cue(12, 3) - t0 + 3;
	return (
		<Shot dur={dur} light="lit-lab" cam={[{f: 0, pos: [0.5, 1.4, 1.8], tgt: [0, 1.1, -1.3], fov: 46}, {f: dur, pos: [0.15, 1.3, 1.3], tgt: [0, 1.15, -1.3], fov: 48}]}
			set={(f) => <Lab f={f} mood={f >= heal ? 'hero' : 'sick'} />}
			actors={(f) => {
				const healed = f >= heal;
				return [{id: 'd', at: [0, 0, -1.3], ...DOC, light: healed ? 'lit-lab' : 'lit-sick', expr: healed ? 'happy' : 'sick', headTint: healed ? undefined : '#d4efc2',
					jump: healed ? Math.abs(Math.sin((f - heal) * 0.3)) * 120 : 0, armR: healed ? UP : poseAt(f, [[0, [20, 10]], [pill, DRINK], [dur, DRINK]]), armL: healed ? UP : [14, 8],
					handR: !healed && f >= pill - 8 ? <Pill /> : null,
					after: (s) => healed ? <g><Sparkle x={s.head.x - 220 * s.s} y={s.head.y} f={f} at={heal} s={s.s * 1.5} /><Sparkle x={s.head.x + 230 * s.s} y={s.head.y - 120 * s.s} f={f} at={heal + 3} s={s.s * 1.2} /></g> : null}] as Actor[];
			}}
			over={(f) => <g><Flash f={f} at={heal} len={8} /><Label text="ANTIBIÓTICOS" f={f} at={pill - 4} y={190} /><Confetti2D f={f} start={heal} n={45} /></g>} warm={0.08} />
	);
};

// ---------------- 27–28. los que se rieron ----------------
const Shame: React.FC<SP> = ({dur}) => (
	<Shot dur={dur} light="lit-aula" cam={[{f: 0, pos: [0, 1.5, 1.0], tgt: [0, 1.15, -3.3], fov: 44}, {f: dur, pos: [0, 1.48, 0.1], tgt: [0, 1.2, -3.3], fov: 44}]}
		set={(f) => <Aula f={f} />}
		actors={(f) => OLDS(f, {expr: 'embarrassed', armL: [-10, -60], armR: [-10, -60], scaleMul: lerp(1, 0.86, ease(f, 4, dur)), headTilt: 6,
			after: (s) => <Sweat f={f} x={s.head.x} y={s.head.y - 40 * s.s} s={s.s} />} as Partial<Actor>)} warm={0.04} />
);
const Rewrite: React.FC<SP> = ({dur, t0}) => {
	const swap = cue(13, 9) - t0, books = cue(13, 11) - t0;
	return (
		<Shot dur={dur} light="lit-aula" cam={[{f: 0, pos: [1.65, 1.5, 0.2], tgt: [1.65, 1.6, -5.5], fov: 54}, {f: dur, pos: [1.6, 1.55, -0.3], tgt: [1.65, 1.65, -5.5], fov: 53}]}
			set={(f) => <Aula f={f} board={f >= swap ? 'v2' : 'v1'} />}
			actors={(f) => [
				{id: 'o1', at: [2.35, 0, -4.6], ...OLD1, flip: true, expr: 'embarrassed', look: -0.8, armR: [100 + Math.sin(f * 0.9) * 14, -10 + Math.sin(f * 0.9) * 10], armL: [14, 8], handR: f < swap ? <Eraser /> : null},
				{id: 'o2', at: [0.95, 0, -4.0], ...OLD2, expr: f >= books + 6 ? 'shock' : 'embarrassed', armL: [14, 8], armR: [14, 8],
					after: (s) => {
						if (f < books - 6) return null;
						const yy = f < books ? lerp(s.head.y - 900, s.head.y - 160 * s.s, (f - books + 6) / 6) : s.head.y - 160 * s.s;
						return <g>{[0, 1, 2, 3].map((i) => <rect key={i} x={s.head.x - 110 * s.s + (i % 2) * 14 * s.s} y={yy - i * 42 * s.s} width={220 * s.s} height={40 * s.s} rx={6 * s.s} fill={['#7a2b23', '#23477a', '#2f6b3a', '#a8782c'][i]} stroke={INK} strokeWidth={5 * s.s} />)}
							{f >= books && <FloatText f={f} at={books} text="¡BONK!" x={s.head.x + 160 * s.s} y={s.head.y - 300 * s.s} size={80} rot={10} life={25} />}</g>;
					}},
			] as Actor[]}
			over={(f) => <DustPuff f={f} at={swap} x={760} y={560} s={2} />} warm={0.06} />
	);
};

// ---------------- 29–30. Premio Nobel ----------------
const Audience: React.FC<{f: number}> = ({f}) => (
	<g>{Array.from({length: 12}).map((_, i) => { const x = 40 + i * 92 + (i % 2) * 20; const y = 1900 - (i % 2) * 40 + Math.abs(Math.sin(f * 0.25 + i)) * -8; return <g key={i}><ellipse cx={x} cy={y} rx={62} ry={70} fill="#08060c" /><ellipse cx={x} cy={y + 120} rx={100} ry={90} fill="#08060c" /></g>; })}</g>
);
const NobelWide: React.FC<SP> = ({dur, t0}) => (
	<Shot dur={dur} light="lit-stage" cam={[{f: 0, pos: [0, 6.5, 11], tgt: [0, 3, 0], fov: 50}, {f: dur, pos: [0, 2.0, 6.0], tgt: [0, 1.6, 0], fov: 48}]}
		set={(f) => <Stage f={f} />}
		actors={(f) => [{id: 'd', at: [ease(f, 0, 40, -3.4, 0, Easing.out(Easing.quad)), 0, 0.2], ...DOC, outfit: 'tux', base: '#1e1e26', shirt: '#fff', tie: undefined, expr: 'smug', walk: f < 40 ? f * 0.45 : 0, armL: f < 40 ? [Math.sin(f * 0.45) * 22, 8] : [14, 8], armR: [14, 8]} as Actor]}
		over={(f) => <g><Audience f={f} /><Label text="21 AÑOS DESPUÉS" f={f} at={cue(14, 1) - t0} y={190} /></g>} warm={0.05} />
);
const NobelClose: React.FC<SP> = ({dur, t0}) => {
	const prize = cue(14, 13) - t0;
	return (
		<Shot dur={dur} light="lit-stage" cam={[{f: 0, pos: [0, 1.4, 3.3], tgt: [0, 1.25, 0.2], fov: 44}, {f: dur, pos: [0, 1.38, 2.7], tgt: [0, 1.3, 0.2], fov: 46}]}
			set={(f) => <><Stage f={f} spots={f > prize ? 1.6 : 1} /><Confetti3D f={f} start={prize} n={300} /></>}
			actors={(f) => [{id: 'd', at: [0, 0, 0.2], ...DOC, outfit: 'tux', base: '#1e1e26', shirt: '#fff', tie: undefined, medal: f >= prize - 2, expr: f >= prize ? 'happy' : 'smug',
				armL: f >= prize ? UP : [14, 8], armR: poseAt(f, [[0, [20, 10]], [prize - 4, [20, 10]], [prize + 2, UP], [dur, UP]]), jump: f >= prize ? Math.abs(Math.sin((f - prize) * 0.25)) * 40 : 0,
				after: (s) => <Sparkle x={s.x} y={s.y - 330 * s.s} f={f} at={prize} s={s.s * 1.4} />} as Actor]}
			over={(f) => <g><Flash f={f} at={prize} color="#fff3c8" len={8} /><Confetti2D f={f} start={prize} n={70} seed={8} /><Label text="PREMIO NOBEL 2005" f={f} at={prize} y={190} bg="#f6c343" /></g>} warm={0.06} />
	);
};

// ---------------- lista de planos ----------------
export type ShotDef = {from: number; C: React.FC<SP>};
const G = (mode: 'intro' | 'pour' | 'outro'): React.FC<SP> => (p) => <GlassMacro {...p} mode={mode} />;
const CR = (mood: 'laugh' | 'cheer'): React.FC<SP> => (p) => <CrowdShot {...p} mood={mood} />;
const SK = (close: boolean): React.FC<SP> => (p) => <Skeptic {...p} close={close} />;
const PY = (part: 1 | 2): React.FC<SP> => (p) => <Pylori {...p} part={part} />;
const k = (i: number, w: number) => cue(i, w) - 2;
export const SHOTS: ShotDef[] = [
	{from: 0, C: G('intro')}, {from: k(1, 7), C: Hero1},
	{from: LS(2) - 2, C: AulaWide}, {from: k(2, 5), C: AulaTruck}, {from: k(2, 10), C: AulaBoard},
	{from: LS(3) - 2, C: YoungEnters}, {from: k(3, 12), C: CR('laugh')},
	{from: LS(4) - 2, C: SK(false)}, {from: k(4, 7), C: SK(true)},
	{from: LS(5) - 2, C: Stamps}, {from: k(5, 8), C: Lonely},
	{from: LS(6) - 2, C: Sneak}, {from: k(6, 13), C: Sample}, {from: k(6, 20), C: G('pour')}, {from: k(6, 25), C: Drink},
	{from: LS(7) - 2, C: Shrug}, {from: k(7, 3), C: Sick},
	{from: LS(9) - 2, C: Endo}, {from: k(9, 5), C: StomachShot},
	{from: LS(10) - 2, C: Right},
	{from: LS(11) - 2, C: PY(1)}, {from: k(11, 7), C: PY(2)},
	{from: LS(12) - 2, C: Cure}, {from: k(12, 4), C: CR('cheer')},
	{from: LS(14) - 2, C: NobelWide}, {from: k(14, 11), C: NobelClose},
];
