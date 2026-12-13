import React from 'react';
import {AbsoluteFill, Audio, Composition, Img, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/montserrat/900.css';
import timing from '../../../trancon/timing.json';
import AN from './tranconAnchors.json';
import {Character, HEAD_Y, LightDefs, R as HEAD_R} from './rig2';
import {ease, poseAt, pop, valAt} from './fx2';

// "Trancón fantasma": tomas renderizadas en Blender (mundo 3D realista) + personajes 2D + subtítulos de una palabra.
const FPS = 30;
const OFF = 0.3; // la voz empieza a los 0.3 s
type P = [number, number, number];
const A = AN as unknown as Record<string, Record<string, P>>;
const sc = timing.scenes;
const at = (s: number) => Math.round((s + OFF) * FPS);
const S = (i: number) => at(sc[i - 1].start); // inicio de la frase i (1..13)
const wordAt = (line: number, w: string) => {
	const ws = sc[line - 1].words;
	const k = ws.find((x) => x.w.toLowerCase().replace(/[^a-záéíóúñü]/g, '').startsWith(w));
	return at(k ? k.s : sc[line - 1].start);
};
export const END = at(sc[sc.length - 1].end) + 24;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// ------------------------------------------------------------------ utilidades
const Shake: React.FC<{amt?: number; children: React.ReactNode}> = ({amt = 1, children}) => {
	const f = useCurrentFrame();
	const x = (Math.sin(f * 0.21) * 3 + Math.sin(f * 0.53 + 1) * 1.6) * amt;
	const y = (Math.sin(f * 0.17 + 2) * 3 + Math.sin(f * 0.61) * 1.4) * amt;
	const r = Math.sin(f * 0.11 + 0.5) * 0.18 * amt;
	return <AbsoluteFill style={{transform: `translate(${x}px, ${y}px) rotate(${r}deg) scale(${1 + 0.012 * amt})`}}>{children}</AbsoluteFill>;
};

/** Contenedor con zoom de cámara (Ken Burns) alrededor de un punto. Todo lo de adentro se mueve junto. */
const Cam: React.FC<{s0?: number; s1?: number; cx?: number; cy?: number; dur: number; punch?: boolean; children: React.ReactNode}> = ({s0 = 1, s1 = 1.06, cx = 540, cy = 960, dur, punch = true, children}) => {
	const f = useCurrentFrame();
	const k = interpolate(f, [0, dur], [s0, s1], cl) * (punch ? interpolate(f, [0, 7], [1.05, 1], {...cl}) : 1);
	return <AbsoluteFill style={{transformOrigin: `${cx}px ${cy}px`, transform: `scale(${k})`}}>{children}</AbsoluteFill>;
};

const Plate: React.FC<{src: string}> = ({src}) => <Img src={staticFile(`trancon/${src}.png`)} style={{position: 'absolute', width: 1080, height: 1920, objectFit: 'cover'}} />;
const Clip: React.FC<{dir: string; n: number; start?: number}> = ({dir, n, start = 1}) => {
	const f = useCurrentFrame();
	const i = Math.min(n, start + f);
	return <Img src={staticFile(`${dir}/f${String(i).padStart(4, '0')}.png`)} style={{position: 'absolute', width: 1080, height: 1920, objectFit: 'cover'}} />;
};

const Svg: React.FC<{children: React.ReactNode}> = ({children}) => (
	<svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
		<LightDefs />
		<defs>
			<filter id="dusk" colorInterpolationFilters="sRGB"><feColorMatrix type="matrix" values="1.0 0 0 0 0.02  0 0.86 0 0 0  0 0 0.78 0 0  0 0 0 1 0" /></filter>
			<filter id="day" colorInterpolationFilters="sRGB"><feColorMatrix type="matrix" values="1.0 0 0 0 0  0 0.97 0 0 0  0 0 0.92 0 0  0 0 0 1 0" /></filter>
			<filter id="sh" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10" /></filter>
		</defs>
		{children}
	</svg>
);

/** Policía parado en el mundo: pies en el ancla, alto según la proyección de 1.75 m */
const officerProps = {outfit: 'suit' as const, base: '#2c3e66', shirt: '#e9eef2', tie: '#1d2a44', shoes: '#111', hair: 'side' as const, hairColor: '#2a1a10', cap: '#22325a', vest: true, seed: 4};
const Officer: React.FC<{shot: string; f: number; light?: string; shadow?: number; pos?: [number, number, number]; [k: string]: unknown}> = ({shot, f, light = 'dusk', shadow = 0.45, pos, ...rest}) => {
	const a = A[shot];
	const [x, y] = pos ? [pos[0], pos[1]] : a.officer;
	const h = pos ? pos[2] : Math.abs(a.officer[1] - a.officer_top[1]);
	const s = h / 680;
	return (
		<g>
			<ellipse cx={x + 10 * s} cy={y + 4 * s} rx={150 * s} ry={30 * s} fill="#000" opacity={shadow} filter="url(#sh)" />
			<Character x={x} y={y} s={s} frame={f} light={light} {...officerProps} {...(rest as object)} />
		</g>
	);
};

/** Conductor visto por la ventana del carro (solo cabeza y hombros, recortado a la ventana) */
const Driver: React.FC<{shot: string; id: string; f: number; light?: string; dx?: number; [k: string]: unknown}> = ({shot, id, f, light = 'dusk', dx = 0, ...rest}) => {
	const a = A[shot];
	const w = [a[`${id}_w0`], a[`${id}_w1`], a[`${id}_w2`], a[`${id}_w3`]];
	const winH = Math.abs(w[3][1] - w[0][1]);
	const s = (winH * 0.62) / (2 * HEAD_R);
	const xs = w.map((p) => p[0]);
	const hx = Math.min(...xs) + (Math.max(...xs) - Math.min(...xs)) * 0.6;
	const hy = a[`${id}_head`][1];
	const cid = `win${shot}${id}`;
	return (
		<g>
			<defs><clipPath id={cid}><polygon points={w.map((p) => `${p[0]},${p[1]}`).join(' ')} /></clipPath></defs>
			<g clipPath={`url(#${cid})`}>
				<polygon points={w.map((p) => `${p[0]},${p[1]}`).join(' ')} fill="#2b3440" opacity={0.55} />
				<Character x={hx + dx} y={hy + winH * 0.12 - HEAD_Y * s} s={s} frame={f} light={light} noLegs {...(rest as object)} />
				<polygon points={w.map((p) => `${p[0]},${p[1]}`).join(' ')} fill="url(#glassG)" opacity={0.35} />
			</g>
			<defs><linearGradient id="glassG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#fff" stopOpacity="0.5" /><stop offset="0.4" stopColor="#fff" stopOpacity="0" /><stop offset="1" stopColor="#9cc" stopOpacity="0.15" /></linearGradient></defs>
		</g>
	);
};

const Phone: React.FC<{f: number; glow?: boolean}> = ({f, glow = true}) => (
	<g transform="rotate(-12) translate(-26 -96)">
		{glow && <ellipse cx={26} cy={44} rx={70} ry={80} fill="#9fd4ff" opacity={0.22 + 0.06 * Math.sin(f * 0.5)} filter="url(#sh)" />}
		<rect x={0} y={0} width={52} height={92} rx={9} fill="#14161a" stroke="#1f1510" strokeWidth={5} />
		<rect x={5} y={8} width={42} height={72} rx={4} fill="#7ec8ff" />
		<rect x={10} y={16} width={30} height={7} rx={3} fill="#fff" opacity={0.85} />
		<rect x={10} y={30} width={22} height={7} rx={3} fill="#fff" opacity={0.6} />
	</g>
);

const Tag: React.FC<{text: string; f: number; at: number; x?: number; y?: number; color?: string; size?: number; rot?: number}> = ({text, f, at: a, x = 540, y = 330, color = '#ffd400', size = 64, rot = -3}) => {
	const p = pop(f, a, 10);
	if (p <= 0) return null;
	return (
		<div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%, -50%) rotate(${rot}deg) scale(${p})`}}>
			<div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: size, color: '#111', background: color, padding: '10px 26px', borderRadius: 14, border: '7px solid #111', boxShadow: '0 10px 0 rgba(0,0,0,0.45)', whiteSpace: 'nowrap'}}>{text}</div>
		</div>
	);
};

const Cross: React.FC<{p: number}> = ({p}) => (
	<g opacity={p} transform={`scale(${0.6 + 0.4 * p})`}>
		<line x1={-70} y1={-70} x2={70} y2={70} stroke="#e8201c" strokeWidth={26} strokeLinecap="round" />
		<line x1={70} y1={-70} x2={-70} y2={70} stroke="#e8201c" strokeWidth={26} strokeLinecap="round" />
	</g>
);
const IconBg: React.FC = () => <circle r={105} fill="#fff" stroke="#111" strokeWidth={10} />;
const IconCrash: React.FC = () => (
	<g><IconBg /><path d="M -10 -80 L 12 -30 L 66 -52 L 34 -6 L 80 26 L 24 30 L 30 84 L -4 42 L -46 76 L -38 24 L -86 10 L -40 -14 L -62 -60 L -18 -40 Z" fill="#ff9f1a" stroke="#111" strokeWidth={7} strokeLinejoin="round" /></g>
);
const IconLight: React.FC = () => (
	<g><IconBg /><rect x={-34} y={-78} width={68} height={156} rx={16} fill="#2b2f36" stroke="#111" strokeWidth={7} />
		<circle cy={-44} r={18} fill="#e8201c" /><circle cy={0} r={18} fill="#ffcc00" /><circle cy={44} r={18} fill="#22c55e" /></g>
);
const IconCone: React.FC = () => (
	<g><IconBg /><path d="M -14 -76 L 14 -76 L 52 60 L -52 60 Z" fill="#ff6a00" stroke="#111" strokeWidth={7} strokeLinejoin="round" />
		<path d="M -24 -28 L 24 -28 L 32 4 L -32 4 Z" fill="#fff" /><rect x={-74} y={58} width={148} height={20} rx={6} fill="#ff6a00" stroke="#111" strokeWidth={7} /></g>
);

const Ghost: React.FC<{f: number}> = ({f}) => (
	<g transform={`translate(0 ${Math.sin(f * 0.15) * 14})`}>
		<path d="M -110 60 Q -120 -150 0 -160 Q 120 -150 110 60 L 110 120 L 74 92 L 38 124 L 0 92 L -38 124 L -74 92 L -110 120 Z" fill="#f4f7ff" stroke="#111" strokeWidth={10} strokeLinejoin="round" opacity={0.95} />
		<ellipse cx={-40} cy={-40} rx={18} ry={26} fill="#111" /><ellipse cx={40} cy={-40} rx={18} ry={26} fill="#111" />
		<ellipse cx={0} cy={20} rx={22} ry={28} fill="#111" />
	</g>
);

// ------------------------------------------------------------------ tomas
const Hook: React.FC = () => <Clip dir="city" n={150} />;

const ShotP2: React.FC<{dur: number; t0: number}> = ({dur, t0}) => {
	const f = useCurrentFrame();
	const look = Math.sin(f * 0.07) * 0.8;
	return (
		<Shake><Cam dur={dur} s0={1.0} s1={1.09} cx={300} cy={1000}>
			<Plate src="p2" />
			<Svg><Officer shot="p2" f={f} expr="skeptic" look={look} talk={false}
				armR={poseAt(f, [[0, [30, 60]], [30, [30, 60]], [45, [150, -150]], [100, [150, -150]], [115, [30, 60]]])} armL={[25, 70]} /></Svg>
		</Cam></Shake>
	);
};

const ShotP3: React.FC<{dur: number; t0: number}> = ({dur, t0}) => {
	const f = useCurrentFrame();
	const w1 = wordAt(3, 'choques') - t0, w2 = wordAt(3, 'semáforos') - t0, w3 = wordAt(3, 'obras') - t0, wn = wordAt(3, 'absolutamente') - t0;
	const icons = [[w1, <IconCrash key="c" />, 250], [w2, <IconLight key="l" />, 540], [w3, <IconCone key="o" />, 830]] as const;
	const gone = ease(f, wn, wn + 8);
	return (
		<Shake><Cam dur={dur} s0={1.02} s1={1.1}>
			<Plate src="p3" />
			<Svg>
				<Officer shot="p3" pos={[170, 1530, 560]} f={f} expr={f < wn ? 'skeptic' : 'shock'} look={Math.sin(f * 0.1)} armL={poseAt(f, [[0, [20, 10]], [wn - 6, [20, 10]], [wn + 4, [110, 30]]])} armR={poseAt(f, [[0, [20, 10]], [wn - 6, [20, 10]], [wn + 4, [110, 30]]])} />
				{icons.map(([w, el, x], i) => {
					const p = pop(f, w, 9);
					const px = ease(f, w + 8, w + 14);
					return <g key={i} transform={`translate(${x} ${560 + 40 * gone}) scale(${p * (1 - gone)})`}>{el}<Cross p={px} /></g>;
				})}
			</Svg>
		</Cam></Shake>
	);
};

const ShotP4: React.FC<{dur: number; t0: number}> = ({dur, t0}) => {
	const f = useCurrentFrame();
	const zAt = wordAt(5, 'un') - t0; // "Un solo conductor..."
	const [rx, ry] = A.p4.redcar;
	const z = ease(f, zAt - 10, zAt + 6);
	const k = 1 + z * 1.9;
	const ring = pop(f, zAt - 4, 9);
	return (
		<Shake><AbsoluteFill style={{transformOrigin: `${rx}px ${ry}px`, transform: `scale(${k}) translate(${(540 - rx) * z * 0.5}px, ${(900 - ry) * z * 0.5}px)`}}>
			<Cam dur={dur} s0={1.0} s1={1.04} punch>
				<Plate src="p4" />
				<Svg>
					{ring > 0 && <circle cx={rx} cy={ry} r={46 * ring + 4 * Math.sin(f * 0.6)} fill="none" stroke="#ff2a2a" strokeWidth={6} />}
				</Svg>
			</Cam>
		</AbsoluteFill>
			<Svg>
				<g opacity={1 - z}>
					<Character x={250} y={2140} s={1.45} frame={f} light="dusk" {...officerProps} expr={f < zAt - 14 ? 'determined' : 'shock'} armR={[165, -125]} armL={[20, 10]} look={0.6} />
				</g>
			</Svg>
		</Shake>
	);
};

const ShotP5: React.FC<{dur: number; t0: number}> = ({dur, t0}) => {
	const f = useCurrentFrame();
	const fr = wordAt(5, 'frenó') - t0;
	const jolt = f >= fr && f < fr + 8 ? Math.sin((f - fr) * 2.4) * (8 - (f - fr)) * 1.6 : 0;
	return (
		<Shake amt={1.3}><Cam dur={dur} s0={1.06} s1={1.14} cx={540} cy={900}>
			<AbsoluteFill style={{transform: `translate(${jolt}px, 0)`}}>
				<Plate src="p5" />
				<Svg>
					<Driver shot="p5" id="drv" f={f} expr="happy" look={-0.6} headTilt={-8} outfit="suit" base="#7a4a2a" hair="messy" hairColor="#3a2414"
						armR={[150, -150]} handR={<Phone f={f} />} armL={[10, 10]} />
				</Svg>
			</AbsoluteFill>
		</Cam></Shake>
	);
};

const ShotP6: React.FC = () => <Shake amt={0.6}><Clip dir="trancon/p6" n={113} /></Shake>;

const ShotP7a: React.FC<{dur: number; t0: number; title?: boolean}> = ({dur, title}) => {
	const f = useCurrentFrame();
	const dark = title ? ease(f, 0, 8, 0, 0.55) : 0;
	return (
		<Shake amt={0.5}><Cam dur={dur} s0={title ? 1.1 : 1.0} s1={title ? 1.16 : 1.1} cx={540} cy={1100} punch={!title}>
			<Plate src="p7a" />
			<AbsoluteFill style={{background: `rgba(10,14,30,${dark})`}} />
			{!title && <Tag text="MINUTOS DESPUÉS..." f={f} at={2} y={300} />}
			{title && <>
				<Svg><g transform={`translate(540 640) scale(${pop(f, 0, 9) * 1.3})`}><Ghost f={f} /></g></Svg>
				<div style={{position: 'absolute', top: 860, width: 1080, textAlign: 'center', transform: `scale(${pop(f, 6, 10)})`}}>
					<div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 104, lineHeight: 1.0, color: '#fff', WebkitTextStroke: '16px #111', paintOrder: 'stroke fill', textShadow: '0 10px 0 rgba(0,0,0,0.5)'}}>TRANCÓN<br />FANTASMA</div>
				</div>
			</>}
		</Cam></Shake>
	);
};

const ShotP7b: React.FC = () => {
	const f = useCurrentFrame();
	return (
		<Shake amt={0.8}>
			<Clip dir="trancon/p7b" n={96} start={3} />
			<Svg><Driver shot="p7b" id="drv" f={f} expr="laugh" look={0.3} headTilt={Math.sin(f * 0.35) * 8} outfit="suit" base="#7a4a2a" hair="messy" hairColor="#3a2414"
				armR={[150, -150]} handR={<Phone f={f} glow={false} />} armL={[10, 10]} /></Svg>
		</Shake>
	);
};

const ShotP9: React.FC<{dur: number; t0: number}> = ({dur, t0}) => {
	const f = useCurrentFrame();
	const r = wordAt(9, 'reaccionar') - t0;
	const fr = wordAt(9, 'frena') - t0;
	const tm = ease(f, 6, r + 4);
	const [bx, by] = A.p9.d2_w0;
	return (
		<Shake><Cam dur={dur} s0={1.0} s1={1.07} cx={540} cy={900}>
			<Plate src="p9" />
			<Svg>
				<Driver shot="p9" id="d1" f={f} expr="neutral" look={0.8} outfit="suit" base="#3b5d3a" hair="bald" armL={[10, 10]} armR={[10, 10]} />
				<Driver shot="p9" id="d2" f={f} expr={f < r ? 'neutral' : 'shock'} look={f < r ? -0.4 : 0.8} outfit="suit" base="#5a3a6a" hair="bun" hairColor="#5a3825" armL={[10, 10]} armR={[10, 10]} />
				{/* cronómetro de reacción */}
				<g transform={`translate(${Math.max(170, bx + 60)} ${by - 150}) scale(${pop(f, 4, 10)})`}>
					<circle r={78} fill="#fff" stroke="#111" strokeWidth={9} />
					<path d={`M 0 0 L 0 -62 A 62 62 0 ${tm > 0.5 ? 1 : 0} 1 ${62 * Math.sin(tm * 2 * Math.PI)} ${-62 * Math.cos(tm * 2 * Math.PI)} Z`} fill="#ffcc00" opacity={0.85} />
					<rect x={-12} y={-100} width={24} height={20} rx={4} fill="#111" />
					<text y={22} textAnchor="middle" style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 52}} fill="#111">1 s</text>
				</g>
			</Svg>
			<Tag text="¡FRENA MÁS FUERTE!" f={f} at={fr} y={1520} color="#ff4d4d" size={56} />
		</Cam></Shake>
	);
};

const ShotP10: React.FC<{dur: number}> = ({dur}) => {
	const f = useCurrentFrame();
	const wv = interpolate(f, [20, dur], [520, 1350], cl);
	return (
		<Shake amt={0.4}>
			<Clip dir="trancon/p10" n={165} />
			<Svg>
				<g opacity={ease(f, 6, 14)}>
					<g transform="translate(130 1300)">
						<path d="M -26 260 L -26 40 L -64 40 L 0 -40 L 64 40 L 26 40 L 26 260 Z" fill="#22c55e" stroke="#111" strokeWidth={8} strokeLinejoin="round" />
					</g>
					<text x={130} y={1640} textAnchor="middle" style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 40}} fill="#fff" stroke="#111" strokeWidth={10} paintOrder="stroke">CARROS</text>
				</g>
				<g opacity={ease(f, 30, 40)} transform={`translate(950 ${wv})`}>
					<path d="M -26 -240 L -26 -20 L -64 -20 L 0 60 L 64 -20 L 26 -20 L 26 -240 Z" fill="#ef4444" stroke="#111" strokeWidth={8} strokeLinejoin="round" />
					<text x={0} y={-270} textAnchor="middle" style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 40}} fill="#fff" stroke="#111" strokeWidth={10} paintOrder="stroke">OLA</text>
				</g>
			</Svg>
		</Shake>
	);
};

const ShotP11: React.FC<{dur: number; t0: number}> = ({t0}) => {
	const f = useCurrentFrame();
	const l12 = S(12) - t0;
	return (
		<Shake amt={0.4}>
			<Clip dir="trancon/p11" n={292} />
			<Tag text="JAPÓN, 2008" f={f} at={4} y={260} />
			<Tag text="22 CARROS" f={f} at={wordAt(11, 'veintidós') - t0} y={400} color="#fff" size={52} rot={2} />
			<Tag text="¡DE LA NADA!" f={f} at={wordAt(12, 'apareció') - t0} y={1520} color="#ff4d4d" size={60} />
			{f > l12 - 6 && null}
		</Shake>
	);
};

const ShotP13: React.FC<{dur: number; t0: number}> = ({dur, t0}) => {
	const f = useCurrentFrame();
	const sp = wordAt(13, 'deja') - t0, su = wordAt(13, 'suelta') - t0;
	return (
		<Shake><Cam dur={dur} s0={1.0} s1={1.08} cx={540} cy={800}>
			<Plate src="p13" />
			<Svg>
				<Officer shot="p13" f={f} light="day" talk expr={f < su ? 'determined' : 'angry'}
					armR={poseAt(f, [[0, [20, 10]], [sp - 4, [20, 10]], [sp + 4, [95, -5]], [su - 4, [95, -5]], [su + 2, [150, -30]]])}
					armL={poseAt(f, [[0, [-10, -6]], [su - 4, [-10, -6]], [su + 2, [60, -120]]])} />
				{f > su && <g transform={`translate(800 560) scale(${pop(f, su, 9) * 1.1})`}>
					<circle r={120} fill="#fff" stroke="#111" strokeWidth={10} /><g transform="scale(1.6) translate(0 46)"><Phone f={f} glow={false} /></g><Cross p={ease(f, su + 6, su + 12)} />
				</g>}
			</Svg>
		</Cam></Shake>
	);
};

// ------------------------------------------------------------------ montaje
type Shot = {from: number; C: React.FC<{dur: number; t0: number}>};
const SHOTS: Shot[] = [
	{from: 0, C: Hook},
	{from: S(2), C: ShotP2},
	{from: S(3), C: ShotP3},
	{from: S(4), C: ShotP4},
	{from: wordAt(5, 'frenó') - 14, C: ShotP5},
	{from: S(6), C: ShotP6},
	{from: S(7), C: (p) => <ShotP7a {...p} />},
	{from: wordAt(7, 'mientras') - 3, C: ShotP7b},
	{from: S(8), C: (p) => <ShotP7a {...p} title />},
	{from: S(9), C: ShotP9},
	{from: S(10), C: ShotP10},
	{from: S(11), C: ShotP11},
	{from: S(13), C: ShotP13},
];

const Captions: React.FC = () => {
	const f = useCurrentFrame();
	const t = f / FPS - OFF;
	let cur: {w: string; s: number} | null = null;
	for (const s of sc) {
		if (t < s.start - 0.05 || t > s.end + 0.15) continue;
		for (const w of s.words) if (t >= w.s - 0.03) cur = w;
	}
	if (!cur) return null;
	const local = f - at(cur.s);
	const k = interpolate(local, [0, 2, 5], [0.82, 1.07, 1], cl);
	const word = cur.w.replace(/^[¿¡]+/, '');
	return (
		<AbsoluteFill style={{pointerEvents: 'none'}}>
			<div style={{position: 'absolute', top: 1250, width: 1080, textAlign: 'center', transform: `scale(${k})`}}>
				<span style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 72, color: '#fff', WebkitTextStroke: '13px #000', paintOrder: 'stroke fill', textShadow: '0 6px 0 rgba(0,0,0,0.45)'}}>{word}</span>
			</div>
		</AbsoluteFill>
	);
};

const Trancon: React.FC = () => (
	<AbsoluteFill style={{background: '#000'}}>
		{SHOTS.map((s, i) => {
			const to = i + 1 < SHOTS.length ? SHOTS[i + 1].from : END;
			const C = s.C;
			return <Sequence key={i} from={s.from} durationInFrames={to - s.from} name={`Plano ${i + 1}`}><C dur={to - s.from} t0={s.from} /></Sequence>;
		})}
		<Captions />
		<Sequence from={Math.round(OFF * FPS)}><Audio src={staticFile('trancon/voz.wav')} /></Sequence>
		<Audio src={staticFile('trancon/sfx.wav')} />
	</AbsoluteFill>
);

export const TranconRoot: React.FC = () => <Composition id="Trancon" component={Trancon} durationInFrames={END} fps={FPS} width={1080} height={1920} />;
export {SHOTS};
