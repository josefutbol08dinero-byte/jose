import React from 'react';
import {AbsoluteFill, Audio, Composition, Img, Sequence, interpolate, random, staticFile, useCurrentFrame} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/montserrat/900.css';
import timing from '../../../semaforo/timing.json';
import plan from '../../../semaforo/shots.json';
import AN from './semaforoAnchors.json';
import {Character, LightDefs} from './rig2';
import {ease, poseAt, pop} from './fx2';

// "El primer semáforo": tomas 3D animadas en Blender (15 fps, cámara en movimiento) + personajes 2D anclados por cuadro.
const FPS = 30;
const OFF = plan.off;
type P = [number, number, number];
type Shot = {shot: string; n: number; anchors: Record<string, P[]>};
const A = AN as unknown as Record<string, Shot>;
const sc = timing.scenes;
const at = (s: number) => Math.round(s * FPS); // segundos de video -> cuadro
const ev = (k: keyof typeof plan.events) => at(plan.events[k]);
const wordT = (line: number, w: string, nth = 0) => {
	const ws = sc[line - 1].words.filter((x) => x.w.toLowerCase().replace(/[^a-záéíóúñü]/g, '').startsWith(w));
	return at((ws[nth] ?? ws[0]).s + OFF);
};
export const END = at(plan.end);
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const T0: Record<string, number> = Object.fromEntries(plan.shots.map((s) => [s.name, at(s.t0)]));

/** posición proyectada de un ancla en el cuadro local f (30 fps), interpolando los cuadros de 15 fps */
const an = (shot: string, key: string, f: number): P => {
	const arr = A[shot].anchors[key];
	const u = Math.max(0, Math.min(arr.length - 1, f / 2));
	const i = Math.floor(u), j = Math.min(arr.length - 1, i + 1), t = u - i;
	return [arr[i][0] + (arr[j][0] - arr[i][0]) * t, arr[i][1] + (arr[j][1] - arr[i][1]) * t, arr[i][2]];
};

// ------------------------------------------------------------------ utilidades
const Shake: React.FC<{amt?: number; children: React.ReactNode}> = ({amt = 1, children}) => {
	const f = useCurrentFrame();
	const x = (Math.sin(f * 0.21) * 3 + Math.sin(f * 0.53 + 1) * 1.6) * amt;
	const y = (Math.sin(f * 0.17 + 2) * 3 + Math.sin(f * 0.61) * 1.4) * amt;
	const r = Math.sin(f * 0.11 + 0.5) * 0.18 * amt;
	return <AbsoluteFill style={{transform: `translate(${x}px, ${y}px) rotate(${r}deg) scale(${1 + 0.012 * amt})`}}>{children}</AbsoluteFill>;
};
/** sacudida fuerte que decae después de un golpe */
const Kick: React.FC<{at: number; amt?: number; children: React.ReactNode}> = ({at: a, amt = 30, children}) => {
	const f = useCurrentFrame();
	const k = f < a ? 0 : Math.exp(-(f - a) / 7) * amt;
	const x = Math.sin(f * 2.7) * k, y = Math.cos(f * 3.3) * k;
	return <AbsoluteFill style={{transform: `translate(${x}px, ${y}px) scale(${1 + k / 600})`}}>{children}</AbsoluteFill>;
};

/** Secuencia de 15 fps con mezcla entre cuadros (movimiento más suave a 30 fps) */
const Clip: React.FC<{shot: string; style?: React.CSSProperties}> = ({shot, style}) => {
	const f = useCurrentFrame();
	const n = A[shot].n;
	const u = Math.min(n - 1, f / 2);
	const i = Math.floor(u) + 1;
	const t = u - Math.floor(u);
	const src = (k: number) => staticFile(`semaforo/${shot}/f${String(Math.min(n, k)).padStart(4, '0')}.png`);
	const st: React.CSSProperties = {position: 'absolute', width: 1080, height: 1920, objectFit: 'cover', ...style};
	return (
		<>
			<Img src={src(i)} style={st} />
			{t > 0 && i < n && <Img src={src(i + 1)} style={{...st, opacity: t}} />}
		</>
	);
};

const Svg: React.FC<{children: React.ReactNode}> = ({children}) => (
	<svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
		<LightDefs />
		<defs>
			<filter id="lon" colorInterpolationFilters="sRGB"><feColorMatrix type="matrix" values="0.8 0 0 0 0.02  0 0.82 0 0 0.02  0 0 0.92 0 0.03  0 0 0 1 0" /></filter>
			<filter id="lonwarm" colorInterpolationFilters="sRGB"><feColorMatrix type="matrix" values="1.0 0 0 0 0.04  0 0.8 0 0 0  0 0 0.62 0 0  0 0 0 1 0" /></filter>
			<filter id="night" colorInterpolationFilters="sRGB"><feColorMatrix type="matrix" values="0.55 0 0 0 0  0 0.6 0 0 0  0 0 0.8 0 0.02  0 0 0 1 0" /></filter>
			<filter id="day" colorInterpolationFilters="sRGB"><feColorMatrix type="matrix" values="1.0 0 0 0 0  0 0.97 0 0 0  0 0 0.92 0 0  0 0 0 1 0" /></filter>
			<filter id="sh" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10" /></filter>
			<filter id="blur6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" /></filter>
			<filter id="blur20" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="20" /></filter>
			<radialGradient id="fireG"><stop offset="0" stopColor="#fff8d0" /><stop offset="0.35" stopColor="#ffd040" /><stop offset="0.7" stopColor="#ff6a10" /><stop offset="1" stopColor="#c01a00" stopOpacity="0" /></radialGradient>
			<radialGradient id="smokeG"><stop offset="0" stopColor="#5c5853" stopOpacity="0.95" /><stop offset="0.6" stopColor="#4a4642" stopOpacity="0.6" /><stop offset="1" stopColor="#3a3632" stopOpacity="0" /></radialGradient>
			<radialGradient id="steamG"><stop offset="0" stopColor="#d8dde6" stopOpacity="0.75" /><stop offset="1" stopColor="#d8dde6" stopOpacity="0" /></radialGradient>
			<radialGradient id="gasG"><stop offset="0" stopColor="#b6ff5a" stopOpacity="0.95" /><stop offset="1" stopColor="#4fd61a" stopOpacity="0" /></radialGradient>
		</defs>
		{children}
	</svg>
);

const Vignette: React.FC<{amt?: number}> = ({amt = 0.55}) => (
	<AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,${amt}) 100%)`, pointerEvents: 'none'}} />
);
const Grain: React.FC<{op?: number}> = ({op = 0.08}) => {
	const f = useCurrentFrame();
	return (
		<svg width={1080} height={1920} style={{position: 'absolute', opacity: op, mixBlendMode: 'overlay'}}>
			<filter id={`gr${f % 4}`}><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={f % 37} /></filter>
			<rect width={1080} height={1920} filter={`url(#gr${f % 4})`} />
		</svg>
	);
};

// ------------------------------------------------------------------ personajes
const BOBBY = {outfit: 'suit' as const, tunic: '#1b2440', base: '#1b2440', shirt: '#1b2440', shoes: '#0d0d0d', hair: 'side' as const, hairColor: '#3a2414', helmet: '#141b33', mustache: true, sleeve: '#34427a', glove: '#f4f4f0'};
const POTTS = {outfit: 'suit' as const, tunic: '#26304e', base: '#26304e', shirt: '#26304e', shoes: '#111', hair: 'side' as const, hairColor: '#3a2a1a', cap: '#1d2540', mustache: true, sleeve: '#3a4670', glove: '#f4f4f0'};
const MODERN = {outfit: 'suit' as const, base: '#2c3e66', shirt: '#e9eef2', tie: '#1d2a44', shoes: '#111', hair: 'side' as const, hairColor: '#2a1a10', cap: '#22325a', vest: true, seed: 4};
const COACH = {outfit: 'suit' as const, base: '#2a2220', shirt: '#ddd', shoes: '#111', hair: 'grey' as const, hairColor: '#777', cap: '#151515', seed: 9};

type CP = Record<string, unknown>;
/** personaje de pie en el mundo 3D: pies en el ancla, alto proyectado */
const Person: React.FC<{shot: string; id: string; f: number; who?: CP; light?: string; shadow?: number; dx?: number; dy?: number; hScale?: number; rot?: number; scr?: [number, number, number]; refF?: number; [k: string]: unknown}> = ({shot, id, f, who = BOBBY, light = 'lon', shadow = 0.4, dx = 0, dy = 0, hScale = 1, rot = 0, scr, refF = 0, ...rest}) => {
	const p = an(shot, id, f), t = an(shot, id + '_top', f);
	if (p[2] <= 0) return null;
	const p0 = an(shot, id, refF);
	// scr: posición en pantalla fija [x, y, alto] + paralaje de la cámara
	const h = scr ? scr[2] : Math.abs(p[1] - t[1]) * hScale;
	const s = h / 680;
	const x = scr ? scr[0] + (p[0] - p0[0]) * 0.7 : p[0] + dx * s, y = scr ? scr[1] + (p[1] - p0[1]) * 0.3 : p[1] + dy * s;
	return (
		<g>
			<ellipse cx={x + 10 * s} cy={y + 4 * s} rx={150 * s} ry={30 * s} fill="#000" opacity={shadow} filter="url(#sh)" />
			<g transform={`rotate(${rot} ${x} ${y - h * 0.35})`}><Character x={x} y={y} s={s} frame={f} light={light} {...who} {...(rest as object)} /></g>
		</g>
	);
};

/** Caballo 2D con ciclo de caminar. Pies en (x,y), mira hacia +x (flip para -x). Alto total 340 unidades. */
const Horse: React.FC<{x: number; y: number; s: number; f: number; flip?: boolean; color?: string; light?: string}> = ({x, y, s, f, flip, color = '#5a3a22', light = 'lon'}) => {
	const w = f * 0.42;
	const INK = '#1f1510';
	const leg = (hx: number, ph: number) => {
		const a = Math.sin(w + ph) * 22;
		const kx = hx + Math.sin(((a) * Math.PI) / 180) * 70, ky = -80;
		const fx = kx + Math.sin(((a * 1.4 - 10) * Math.PI) / 180) * 75, fy = -Math.max(0, Math.sin(w + ph)) * 14;
		return <g><polyline points={`${hx},-150 ${kx},${ky} ${fx},${fy}`} stroke={INK} strokeWidth={14} fill="none" strokeLinecap="round" strokeLinejoin="round" /><rect x={fx - 12} y={fy - 10} width={24} height={14} rx={3} fill="#151010" /></g>;
	};
	const bob = Math.abs(Math.sin(w)) * 6;
	return (
		<g transform={`translate(${x} ${y}) scale(${(flip ? -1 : 1) * s} ${s})`} filter={`url(#${light})`}>
			<g transform={`translate(0 ${-bob})`}>
				{leg(-70, Math.PI)}{leg(70, 0)}
				<path d="M -120 -200 Q -150 -150 -168 -90 Q -150 -130 -132 -160" stroke={INK} strokeWidth={22} fill="none" strokeLinecap="round" />
				<ellipse cx={0} cy={-185} rx={128} ry={58} fill={color} stroke={INK} strokeWidth={9} />
				<path d="M 80 -210 Q 112 -268 150 -300 L 186 -282 Q 150 -248 128 -188 Z" fill={color} stroke={INK} strokeWidth={9} strokeLinejoin="round" />
				<path d={`M 140 -306 Q 196 -316 214 -270 Q 220 -250 200 -246 L 160 -262 Z`} fill={color} stroke={INK} strokeWidth={9} strokeLinejoin="round" />
				<path d="M 150 -306 L 156 -332 L 168 -308 Z" fill={color} stroke={INK} strokeWidth={6} />
				<circle cx={178} cy={-288} r={6} fill={INK} />
				<path d="M 96 -214 Q 120 -270 148 -300" stroke="#1a120c" strokeWidth={16} fill="none" strokeLinecap="round" />
				<path d="M 20 -240 Q 0 -246 -40 -240 L -40 -200 L 20 -200 Z" fill="#2b1d14" opacity={0.85} />
				<path d="M -60 -215 Q 0 -232 60 -215" stroke="rgba(255,255,255,0.22)" strokeWidth={9} fill="none" strokeLinecap="round" />
				{leg(-50, 0.2)}{leg(90, Math.PI + 0.2)}
			</g>
		</g>
	);
};
const HorseAt: React.FC<{shot: string; i: number; f: number; light?: string}> = ({shot, i, f, light}) => {
	const p = an(shot, `horse${i}`, f), t = an(shot, `horse${i}_top`, f), b = an(shot, `horse${i}_back`, f);
	if (p[2] <= 0) return null;
	const s = Math.abs(p[1] - t[1]) / 330;
	if (s > 1.5) return null; // demasiado cerca de la cámara
	const flip = p[0] < b[0];
	const cols = ['#5a3a22', '#2a1d16', '#8a8478', '#6b4a2e'];
	return (
		<g>
			<ellipse cx={p[0]} cy={p[1] + 4 * s} rx={190 * s} ry={30 * s} fill="#000" opacity={0.35} filter="url(#sh)" />
			<Horse x={p[0]} y={p[1]} s={s} f={f + i * 7} flip={flip} color={cols[i % 4]} light={light} />
		</g>
	);
};
const Coachman: React.FC<{shot: string; i: number; f: number; light?: string}> = ({shot, i, f, light = 'lon'}) => {
	const p = an(shot, `coach${i}`, f), t = an(shot, `coach${i}_top`, f);
	if (p[2] <= 0) return null;
	const s = Math.abs(p[1] - t[1]) / 520;
	if (s > 1.0) return null;
	return <Character x={p[0]} y={p[1] + 200 * s} s={s} frame={f + i * 13} light={light} noLegs {...COACH} armL={[60, 40]} armR={[60, 40]} />;
};

// ------------------------------------------------------------------ efectos
const Boom: React.FC<{f: number; at: number; x: number; y: number; s?: number}> = ({f, at: a, x, y, s = 1}) => {
	const t = f - a;
	if (t < 0) return null;
	const fire = Math.max(0, 1 - t / 16);
	return (
		<g>
			<circle cx={x} cy={y} r={(80 + t * 46) * s} fill="url(#fireG)" opacity={fire} />
			{Array.from({length: 9}).map((_, k) => {
				const ang = (k / 9) * Math.PI * 2 + random(`b${k}`) * 0.5;
				const d = (40 + t * (14 + 10 * random(`d${k}`))) * s;
				return <circle key={k} cx={x + Math.cos(ang) * d} cy={y + Math.sin(ang) * d * 0.7 - t * 4 * s} r={(70 + t * 9) * s * (0.6 + random(`r${k}`) * 0.6)} fill="url(#fireG)" opacity={fire * 0.9} />;
			})}
			{Array.from({length: 22}).map((_, k) => {
				const ang = random(`sa${k}`) * Math.PI * 2;
				const sp = (18 + 30 * random(`sv${k}`)) * s;
				const x1 = x + Math.cos(ang) * sp * t, y1 = y + Math.sin(ang) * sp * t + 0.8 * t * t * s;
				const op = Math.max(0, 1 - t / (14 + 10 * random(`sl${k}`)));
				return <line key={`s${k}`} x1={x1} y1={y1} x2={x1 - Math.cos(ang) * sp * 1.3} y2={y1 - Math.sin(ang) * sp * 1.3} stroke="#ffd36a" strokeWidth={6 * s} strokeLinecap="round" opacity={op} />;
			})}
			{Array.from({length: 10}).map((_, k) => {
				const tt = t - 4;
				if (tt < 0) return null;
				const ang = -Math.PI / 2 + (random(`m${k}`) - 0.5) * 2.4;
				const d = (30 + tt * 9) * s;
				return <circle key={`m${k}`} cx={x + Math.cos(ang) * d} cy={y + Math.sin(ang) * d - tt * 6 * s} r={(60 + tt * 7) * s} fill="url(#smokeG)" opacity={Math.max(0, 0.85 - tt / 60)} />;
			})}
		</g>
	);
};
const Flash: React.FC<{f: number; at: number; len?: number; color?: string}> = ({f, at: a, len = 10, color = '#fff6d8'}) => {
	const o = interpolate(f, [a - 1, a, a + len], [0, 1, 0], cl);
	return o > 0 ? <AbsoluteFill style={{background: color, opacity: o, mixBlendMode: 'screen'}} /> : null;
};
const Smoke: React.FC<{f: number; x: number; y: number; s: number; n?: number; rate?: number; color?: string; grad?: string}> = ({f, x, y, s, n = 14, grad = 'smokeG'}) => (
	<g>
		{Array.from({length: n}).map((_, k) => {
			const life = 60;
			const t = ((f + k * (life / n)) % life) / life;
			const dx = Math.sin(k * 2.1 + t * 3) * 60 * s * t + 40 * s * t;
			return <circle key={k} cx={x + dx} cy={y - t * 700 * s} r={(60 + 220 * t) * s} fill={`url(#${grad})`} opacity={Math.min(1, Math.sin(t * Math.PI) * 1.4)} />;
		})}
	</g>
);
const Tag: React.FC<{text: string; f: number; at: number; x?: number; y?: number; color?: string; size?: number; rot?: number; ink?: string}> = ({text, f, at: a, x = 540, y = 330, color = '#ffd400', size = 64, rot = -3, ink = '#111'}) => {
	const p = pop(f, a, 10);
	if (p <= 0) return null;
	return (
		<div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%, -50%) rotate(${rot}deg) scale(${p})`}}>
			<div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: size, color: ink, background: color, padding: '10px 26px', borderRadius: 14, border: '7px solid #111', boxShadow: '0 10px 0 rgba(0,0,0,0.45)', whiteSpace: 'nowrap'}}>{text}</div>
		</div>
	);
};
const Cross: React.FC<{p: number; s?: number}> = ({p, s = 1}) => (
	<g opacity={p} transform={`scale(${(0.6 + 0.4 * p) * s})`}>
		<line x1={-70} y1={-70} x2={70} y2={70} stroke="#e8201c" strokeWidth={26} strokeLinecap="round" />
		<line x1={70} y1={-70} x2={-70} y2={70} stroke="#e8201c" strokeWidth={26} strokeLinecap="round" />
	</g>
);
const Ring: React.FC<{x: number; y: number; f: number; at: number; color?: string; r?: number}> = ({x, y, f, at: a, color = '#ff2a2a', r = 60}) => {
	const p = pop(f, a, 9);
	return p > 0 ? <circle cx={x} cy={y} r={r * p + 5 * Math.sin(f * 0.5)} fill="none" stroke={color} strokeWidth={8} /> : null;
};
const IconBg: React.FC = () => <circle r={105} fill="#fff" stroke="#111" strokeWidth={10} />;
const IconBolt: React.FC = () => <g><IconBg /><path d="M 14 -84 L -46 10 L -4 10 L -18 84 L 48 -14 L 4 -14 Z" fill="#ffd400" stroke="#111" strokeWidth={8} strokeLinejoin="round" /></g>;
const IconFlame: React.FC<{f: number}> = ({f}) => (
	<g><IconBg /><path d={`M 0 76 Q -60 70 -56 16 Q -50 -26 -12 -80 Q -6 -40 20 -30 Q 26 -60 18 -76 Q 70 -30 60 20 Q 56 72 0 76 Z`} fill="#ff7a1a" stroke="#111" strokeWidth={8} strokeLinejoin="round" transform={`scale(1 ${1 + 0.05 * Math.sin(f * 0.8)})`} />
		<path d="M 0 66 Q -26 62 -24 34 Q -20 10 0 -10 Q 24 14 24 36 Q 24 62 0 66 Z" fill="#4aa8ff" /></g>
);
const IconCrash: React.FC = () => (
	<g><IconBg /><path d="M -10 -80 L 12 -30 L 66 -52 L 34 -6 L 80 26 L 24 30 L 30 84 L -4 42 L -46 76 L -38 24 L -86 10 L -40 -14 L -62 -60 L -18 -40 Z" fill="#ff9f1a" stroke="#111" strokeWidth={7} strokeLinejoin="round" /></g>
);
const IconLight: React.FC<{on?: number}> = ({on = -1}) => (
	<g><IconBg /><rect x={-34} y={-78} width={68} height={156} rx={16} fill="#2b2f36" stroke="#111" strokeWidth={7} />
		{['#e8201c', '#ffb000', '#22c55e'].map((c, k) => <circle key={k} cy={-44 + k * 44} r={18} fill={c} opacity={on < 0 || on === k ? 1 : 0.25} />)}</g>
);
const Lamp: React.FC<{color: string; x: number; y: number; p: number; label?: string}> = ({color, x, y, p, label}) => (
	<g transform={`translate(${x} ${y}) scale(${p})`}>
		<circle r={120} fill={color} opacity={0.35} filter="url(#blur20)" />
		<circle r={70} fill={color} stroke="#111" strokeWidth={10} />
		{label && <text y={150} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={54} fill="#fff" stroke="#000" strokeWidth={12} paintOrder="stroke">{label}</text>}
	</g>
);

// ------------------------------------------------------------------ tomas
type SP = {dur: number; t0: number};

const L1: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	const b = ev('boom1') - t0;
	const [bx, by] = an('l1', 'blast', f);
	const hit = f >= b;
	const fly = ease(f, b, b + 10);
	return (
		<Kick at={b} amt={34}><Shake amt={0.5}>
			<Clip shot="l1" />
			<Svg>
				{[0, 1, 2].map((i) => <HorseAt key={i} shot="l1" i={i} f={f} />)}
				{[0, 1, 2].map((i) => <Coachman key={i} shot="l1" i={i} f={f} />)}
				<Person shot="l1" id="bobby" f={f} light={hit ? 'lonwarm' : 'lon'} expr={hit ? 'shock' : 'determined'} soot={hit ? 1 : 0}
					dx={-420 * fly} dy={0} rot={-30 * fly}
					armR={hit ? [150, -40] : poseAt(f, [[0, [100, 0]], [12, [165, -10]], [24, [100, 0]], [36, [165, -10]], [48, [100, 0]]])}
					armL={hit ? [150, 40] : poseAt(f, [[0, [80, -20]], [18, [20, 10]], [30, [80, -20]], [42, [20, 10]]])} look={0.5} />
				<Boom f={f} at={b} x={bx} y={by} s={1.3} />
			</Svg>
			<Flash f={f} at={b} len={9} />
			<Vignette />
		</Shake></Kick>
	);
};

const L2a: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	return (
		<Shake amt={0.3}>
			<Clip shot="l2a" />
			<Svg>{[0, 1, 2, 3].map((i) => <HorseAt key={i} shot="l2a" i={i} f={f} />)}{[0, 1, 2, 3].map((i) => <Coachman key={i} shot="l2a" i={i} f={f} />)}</Svg>
			<Tag text="LONDRES, 1868" f={f} at={wordT(2, 'mil') - t0} y={300} />
			<Tag text="PARLAMENTO" f={f} at={wordT(2, 'parlamento') - t0} y={430} color="#fff" size={46} rot={2} />
			<Vignette />
			<Grain op={0.06} />
		</Shake>
	);
};

const L2b: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	const t = ev('title2') - t0;
	return (
		<Shake amt={0.3}>
			<Clip shot="l2b" />
			<Svg>
				<HorseAt shot="l2b" i={0} f={f} /><Coachman shot="l2b" i={0} f={f} />
				<Person shot="l2b" id="bobby" f={f} scr={[230, 1800, 520]} expr={f < t ? 'neutral' : 'happy'} armR={poseAt(f, [[0, [10, 6]], [t, [10, 6]], [t + 6, [160, -60]]])} armL={[15, 8]} look={-0.6} />
			</Svg>
			<Tag text="EL PRIMER SEMÁFORO" f={f} at={t} y={330} size={58} />
			<Tag text="DEL MUNDO" f={f} at={t + 8} y={440} color="#fff" size={50} rot={2} />
			<Vignette />
			<Grain op={0.06} />
		</Shake>
	);
};

const L3: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	const el = wordT(3, 'electricidad') - t0, gs = wordT(3, 'gas') - t0, h = wordT(3, 'mano') - t0;
	const [lx, ly] = an('l3', 'lever_hand', f);
	const out = ease(f, gs + 18, gs + 26);
	return (
		<Shake amt={0.3}>
			<Clip shot="l3" />
			<Svg>
				<Person shot="l3" id="bobby" f={f} scr={[820, 1880, 900]} refF={999} expr="determined" look={-0.8} armR={[20, 10]}
					armL={poseAt(f, [[0, [20, 10]], [h - 8, [20, 10]], [h - 2, [120, -40]], [h + 10, [60, 40]]])} />
				<g transform={`translate(300 520) scale(${pop(f, el, 9) * (1 - out)})`}><IconBolt /><Cross p={ease(f, el + 8, el + 14)} /></g>
				<g transform={`translate(780 520) scale(${pop(f, gs, 9) * (1 - out)})`}><IconFlame f={f} /></g>
			</Svg>
			<Tag text="SIN ELECTRICIDAD" f={f} at={el + 4} y={330} color="#fff" size={50} />
			<Tag text="A MANO" f={f} at={h} y={460} size={60} rot={3} />
			<Vignette />
		</Shake>
	);
};

const L4: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	const g = ev('gas4') - t0, op = ev('open4') - t0, b = ev('boom4') - t0;
	const base = an('l4', 'col_base', f), top = an('l4', 'col_top', f);
	const fill = ease(f, g, op - 4);
	const xr = f >= g - 4 && f < b ? ease(f, g - 4, g + 4) : 0;
	const w = Math.abs(base[1] - top[1]) * 0.035;
	const walk = ease(f, 6, op - 10);
	const a = an('l4', 'bobby_a', f), bb = an('l4', 'bobby_b', f);
	const [bx, by] = an('l4', 'blast', f);
	const hit = f >= b;
	const fly = ease(f, b, b + 9);
	// la persona camina de A a B (interpolando dos anclas)
	const px = a[0] + (bb[0] - a[0]) * walk, py = a[1] + (bb[1] - a[1]) * walk;
	const topb = an('l4', 'bobby_top', f);
	const hb = Math.abs(bb[1] - topb[1]) * (0.85 + 0.15 * walk);
	const s = hb / 680;
	const level = base[1] + (top[1] - base[1]) * fill;
	return (
		<Kick at={b} amt={40}><Shake amt={0.4}>
			<Clip shot="l4" />
			<Svg>
				{xr > 0 && <g opacity={xr}>
					<defs><clipPath id="colclip"><rect x={base[0] - w} y={top[1]} width={w * 2} height={base[1] - top[1]} rx={w} /></clipPath></defs>
					<rect x={base[0] - w - 10} y={top[1] - 10} width={w * 2 + 20} height={base[1] - top[1] + 20} rx={w + 10} fill="#0b1a12" opacity={0.75} stroke="#8dff5a" strokeWidth={5} strokeDasharray="18 12" />
					<g clipPath="url(#colclip)">
						<rect x={base[0] - w} y={level} width={w * 2} height={base[1] - level} fill="#7dff3a" opacity={0.55} />
						{Array.from({length: 14}).map((_, k) => {
							const yy = base[1] - ((f * 6 + k * 97) % Math.max(1, base[1] - level));
							return <circle key={k} cx={base[0] + Math.sin(k * 3 + f * 0.2) * w * 0.6} cy={yy} r={6 + (k % 3) * 4} fill="#eaffd0" opacity={0.8} />;
						})}
					</g>
					<circle cx={base[0]} cy={level} r={w * 2.4} fill="url(#gasG)" opacity={0.5 + 0.2 * Math.sin(f * 0.6)} />
				</g>}
				{!hit || fly < 1 ? <g transform={hit ? `translate(${-380 * fly} ${-60 * Math.sin(fly * Math.PI)}) rotate(${-50 * fly} ${px} ${py})` : undefined}>
					<ellipse cx={px} cy={py + 4 * s} rx={150 * s} ry={30 * s} fill="#000" opacity={0.4} filter="url(#sh)" />
					<Character x={px} y={py} s={s} frame={f} light={hit ? 'lonwarm' : 'lon'} {...BOBBY} walk={walk > 0 && walk < 1 ? f * 0.45 : 0}
						expr={hit ? 'shock' : f > op - 14 ? 'skeptic' : 'neutral'} soot={hit ? 1 : 0}
						armR={f > op - 6 ? [95, 10] : [15, 8]} armL={[15, 8]} look={0.6} />
				</g> : null}
				<Boom f={f} at={b} x={bx} y={by} s={1.5} />
			</Svg>
			<Tag text="¡GAS ACUMULADO!" f={f} at={g + 10} y={300} color="#8dff5a" size={52} />
			<Flash f={f} at={b} len={10} />
			<Vignette />
		</Shake></Kick>
	);
};

const L5: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	const [sx, sy] = an('l5', 'smoke', f), st = an('l5', 'smoke_top', f);
	const ss = Math.abs(sy - st[1]) / 900;
	const q = wordT(5, 'quitaron') - t0, c = wordT(5, 'cuarenta') - t0;
	return (
		<Shake amt={0.5}>
			<Clip shot="l5" />
			<Svg>
				<Smoke f={f} x={sx} y={sy} s={ss * 1.2} n={16} />
				{/* policía herido y ayudantes: posición en pantalla + paralaje de la cámara */}
				{(() => {
					const s0 = an('l5', 'smoke', 0);
					const px = (sx - s0[0]) * 1.4, py = (sy - s0[1]) * 1.4;
					const hs = 0.5;
					return <g transform={`translate(${px} ${py})`}>
						<ellipse cx={300} cy={1700} rx={260} ry={40} fill="#000" opacity={0.45} filter="url(#sh)" />
						<g transform="translate(300 1700) rotate(-84)"><Character x={0} y={110} s={hs} frame={f} light="lonwarm" {...BOBBY} helmet={undefined} bandage soot={0.8} expr="sick" armL={[40, 60]} armR={[150, 30]} /></g>
						<g transform="translate(110 1560)">
							{[0, 1, 2].map((k) => {
								const a = f * 0.15 + (k * Math.PI * 2) / 3;
								return <path key={k} transform={`translate(${Math.cos(a) * 60} ${Math.sin(a) * 20}) scale(1.6)`} d="M 0 -20 L 6 -6 L 20 -6 L 9 3 L 13 18 L 0 9 L -13 18 L -9 3 L -20 -6 L -6 -6 Z" fill="#ffd400" stroke="#111" strokeWidth={3} />;
							})}
						</g>
						<ellipse cx={720} cy={1790} rx={120} ry={24} fill="#000" opacity={0.4} filter="url(#sh)" />
						<Character x={720} y={1790} s={0.62} frame={f} light="lonwarm" {...BOBBY} expr="shock" flip walk={f * 0.5} run armR={[150, -30]} armL={[60, -20]} look={-0.8} />
						<ellipse cx={930} cy={1700} rx={100} ry={20} fill="#000" opacity={0.4} filter="url(#sh)" />
						<Character x={930} y={1700} s={0.5} frame={f + 9} light="lonwarm" {...BOBBY} expr="shock" flip walk={f * 0.5 + 1} run armR={[120, -30]} armL={[140, -40]} look={-0.8} />
					</g>;
				})()}
			</Svg>
			<Tag text="INVENTO RETIRADO" f={f} at={q} y={320} color="#ff4d4d" size={52} ink="#fff" />
			<Tag text="+40 AÑOS SIN SEMÁFOROS" f={f} at={c} y={450} color="#fff" size={46} rot={2} />
			<Vignette />
			<Grain op={0.07} />
		</Shake>
	);
};

const L6: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	const tr = wordT(6, 'trenes') - t0, v = wordT(6, 'verde') - t0, bl = wordT(6, 'blanca') - t0;
	const [x, y] = an('l6', 'sig', f);
	return (
		<Shake amt={0.3}>
			<Clip shot="l6" />
			<Svg>
				<Ring x={x} y={y} f={f} at={bl} color="#fff" r={44} />
				<Lamp color="#22c55e" x={330} y={560} p={pop(f, v, 9) * (1 - ease(f, bl - 2, bl + 4))} />
				<g transform="translate(330 560)"><Cross p={ease(f, v + 6, v + 12) * (1 - ease(f, bl - 2, bl + 4))} /></g>
				<Lamp color="#ffffff" x={540} y={560} p={pop(f, bl, 9)} label="SIGA" />
			</Svg>
			<Tag text="TRENES" f={f} at={tr} y={300} color="#fff" size={56} />
			<Vignette amt={0.6} />
		</Shake>
	);
};

const L7a: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	const c = wordT(7, 'confundía') - t0;
	const [x, y] = an('l7a', 'sig', f);
	const lamps = Object.keys(A.l7a.anchors).filter((k) => k.startsWith('lamp'));
	return (
		<Shake amt={0.7}>
			<Clip shot="l7a" />
			<Svg>
				{lamps.map((k, i) => {
					const p = an('l7a', k, f);
					if (p[2] <= 0 || p[0] < 30 || p[0] > 1050 || p[1] < 100 || p[1] > 1800) return null;
					const s = pop(f, c + i * 3, 9);
					return s > 0 ? <text key={k} x={p[0]} y={p[1] - 40} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={90 * s} fill="#ffd400" stroke="#000" strokeWidth={14} paintOrder="stroke">?</text> : null;
				})}
				{f > c && <text x={x} y={y - 40} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={110 * pop(f, c, 9)} fill="#ffd400" stroke="#000" strokeWidth={14} paintOrder="stroke">?</text>}
			</Svg>
			<Tag text="¿CUÁL ES LA SEÑAL?" f={f} at={c + 10} y={330} size={54} />
			<Vignette amt={0.65} />
		</Shake>
	);
};

const L7b: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	const vr = wordT(7, 'vidrio') - t0, br = ev('break7') - t0, bl = wordT(7, 'blanca', 1) - t0;
	const [x, y] = an('l7b', 'sig', f);
	const crack = ease(f, vr, br - 1);
	return (
		<Kick at={br} amt={14}><Shake amt={0.3}>
			<Clip shot="l7b" />
			<Svg>
				{f < br && crack > 0 && <g stroke="#fff" strokeWidth={5} strokeLinecap="round" opacity={0.9}>
					{Array.from({length: 7}).map((_, k) => {
						const a = (k / 7) * Math.PI * 2 + 0.3;
						const L = 95 * crack;
						return <polyline key={k} fill="none" points={`${x},${y} ${x + Math.cos(a) * L * 0.5 + 8},${y + Math.sin(a) * L * 0.5} ${x + Math.cos(a + 0.15) * L},${y + Math.sin(a + 0.15) * L}`} />;
					})}
				</g>}
				{f >= br && Array.from({length: 16}).map((_, k) => {
					const t = f - br;
					const a = random(`g${k}`) * Math.PI * 2;
					const sp = 10 + 16 * random(`gs${k}`);
					return <polygon key={k} points="-14,-10 16,-4 4,14" fill="#e8201c" stroke="#fff" strokeWidth={2} opacity={Math.max(0, 1 - t / 30)}
						transform={`translate(${x + Math.cos(a) * sp * t} ${y + Math.sin(a) * sp * t + 1.4 * t * t}) rotate(${t * 30 * (k % 2 ? 1 : -1)})`} />;
				})}
			</Svg>
			<Flash f={f} at={br} len={6} color="#ffe0e0" />
			<Tag text="PARE = BLANCO" f={f} at={bl} y={330} color="#ff4d4d" size={54} ink="#fff" />
			<Vignette amt={0.6} />
		</Shake></Kick>
	);
};

const L8: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	const ac = ev('acc8') - t0, gr = ev('green8') - t0;
	const ch = an('l8', 'chimney', f), sg = an('l8', 'sig', f);
	const d = Math.max(4, Math.min(60, ch[2]));
	return (
		<Shake amt={0.8}>
			<Clip shot="l8" />
			<Svg>
				{ch[2] > 0 && <Smoke f={f * 2} x={ch[0]} y={ch[1]} s={Math.min(1.6, 12 / d)} n={18} grad="steamG" />}
				<g transform={`translate(780 520) scale(${pop(f, ac, 9) * (1 - ease(f, gr - 6, gr))})`}><IconCrash /></g>
				{sg[2] > 0 && <Ring x={sg[0]} y={sg[1]} f={f} at={gr} color="#22c55e" r={50} />}
			</Svg>
			<Tag text="ACCIDENTES" f={f} at={ac + 4} y={330} color="#ff4d4d" size={54} ink="#fff" />
			<Tag text="SIGA = VERDE" f={f} at={gr} y={1560} color="#22c55e" size={56} ink="#fff" />
			<Vignette amt={0.6} />
		</Shake>
	);
};

const L9: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	const r = wordT(9, 'rojo') - t0, ds = wordT(9, 'dispersa') - t0, lj = wordT(9, 'lejos') - t0;
	const [x, y] = an('l9', 'red', f);
	const p = pop(f, ds - 6, 11);
	const go = ease(f, ds, ds + 40);
	return (
		<Shake amt={0.3}>
			<Clip shot="l9" />
			<Svg>
				<Ring x={x} y={y} f={f} at={r} r={40} />
				{p > 0 && <g transform={`translate(540 520) scale(${p}) translate(-540 -520)`}>
					<rect x={70} y={300} width={940} height={440} rx={30} fill="#0c1220" opacity={0.82} stroke="#fff" strokeWidth={6} />
					<text x={540} y={360} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={42} fill="#fff">NIEBLA / AIRE</text>
					{Array.from({length: 26}).map((_, k) => <circle key={k} cx={180 + random(`p${k}`) * 760} cy={400 + random(`q${k}`) * 300} r={7} fill="#9aa7b8" opacity={0.6} />)}
					{/* azul: se dispersa pronto */}
					<path d={`M 130 480 ${Array.from({length: 20}).map((_, k) => `L ${130 + k * 18 * go * 1.2} ${480 + Math.sin(k * 1.4) * 22}`).join(' ')}`} stroke="#3b8bff" strokeWidth={10} fill="none" strokeLinecap="round" />
					{go > 0.4 && Array.from({length: 8}).map((_, k) => {
						const a = random(`ba${k}`) * Math.PI * 2;
						const L = 80 * ease(f, ds + 16, ds + 34);
						return <line key={k} x1={420} y1={480} x2={420 + Math.cos(a) * L} y2={480 + Math.sin(a) * L} stroke="#3b8bff" strokeWidth={7} strokeLinecap="round" opacity={0.8} />;
					})}
					{/* rojo: llega lejos */}
					<line x1={130} y1={640} x2={130 + 820 * go} y2={640} stroke="#ff2a2a" strokeWidth={14} strokeLinecap="round" />
					{go > 0.95 && <circle cx={950} cy={640} r={28 + 4 * Math.sin(f * 0.5)} fill="#ff2a2a" />}
					<text x={160} y={540} fontFamily="Montserrat" fontWeight={900} fontSize={34} fill="#3b8bff">SE DISPERSA</text>
					<text x={160} y={700} fontFamily="Montserrat" fontWeight={900} fontSize={34} fill="#ff6a6a">LLEGA MÁS LEJOS</text>
				</g>}
			</Svg>
			<Tag text="¿POR QUÉ ROJO = PARE?" f={f} at={2} y={1580} size={50} />
			<Tag text="SE VE DESDE LEJOS" f={f} at={lj - 6} y={830} color="#ff4d4d" size={50} ink="#fff" rot={2} />
			<Vignette amt={0.6} />
		</Shake>
	);
};

const L10: React.FC<SP> = ({t0}) => {
	const f = useCurrentFrame();
	const m = wordT(10, 'mil') - t0, wp = wordT(10, 'william') - t0, tr = wordT(10, 'tres') - t0, am = wordT(10, 'amarillo') - t0;
	return (
		<Shake amt={0.4}>
			<AbsoluteFill style={{filter: 'sepia(0.75) contrast(1.08) brightness(0.98)'}}>
				<Clip shot="l10" />
				<Svg>
					<Person shot="l10" id="potts" f={f} light="day" hScale={1.35} who={POTTS} expr={f < tr ? 'determined' : 'happy'} talk={false}
						armR={poseAt(f, [[0, [100, 0]], [20, [100, 0]], [30, [165, -20]], [60, [165, -20]], [70, [100, 0]], [tr - 4, [100, 0]], [tr + 4, [160, -60]]])}
						armL={poseAt(f, [[0, [20, 10]], [40, [20, 10]], [50, [100, 10]], [80, [100, 10]], [90, [20, 10]]])} look={-0.4} />
				</Svg>
			</AbsoluteFill>
			<Svg>
				<g transform={`translate(860 760) scale(${pop(f, am, 9) * (1 - ease(f, wp - 6, wp))})`}><IconLight on={1} /></g>
				<g transform={`translate(860 760) scale(${pop(f, tr, 9)})`}><IconLight /></g>
			</Svg>
			<Tag text="DETROIT, 1920" f={f} at={m} y={300} color="#f0d9a8" />
			<Tag text="WILLIAM POTTS" f={f} at={wp} y={420} color="#fff" size={54} rot={2} />
			<Tag text="3 COLORES" f={f} at={tr + 4} y={530} size={56} />
			<Vignette amt={0.7} />
			<Grain op={0.14} />
		</Shake>
	);
};

const L11: React.FC<SP> = ({dur, t0}) => {
	const f = useCurrentFrame();
	const sl = ev('salute11') - t0;
	return (
		<Shake amt={0.3}>
			<Clip shot="l11" />
			<Svg>
				<Person shot="l11" id="officer" f={f} light="day" scr={[850, 1800, 740]} who={MODERN} expr={f < sl ? 'neutral' : 'happy'}
					armR={poseAt(f, [[0, [15, 8]], [sl - 4, [15, 8]], [sl + 4, [150, -160]]])} armL={[15, 8]} look={-0.5} />
			</Svg>
			<Tag text="EN SU HONOR" f={f} at={sl + 6} y={330} size={54} />
			<AbsoluteFill style={{background: '#000', opacity: interpolate(f, [dur - 12, dur], [0, 1], cl)}} />
			<Vignette amt={0.5} />
		</Shake>
	);
};

const COMP: Record<string, React.FC<SP>> = {l1: L1, l2a: L2a, l2b: L2b, l3: L3, l4: L4, l5: L5, l6: L6, l7a: L7a, l7b: L7b, l8: L8, l9: L9, l10: L10, l11: L11};

// ------------------------------------------------------------------ subtítulos (números juntos: 1868, 1920)
const NUMS: [number, string, string][] = [[2, 'mil', '1868'], [10, 'mil', '1920']];
const Captions: React.FC = () => {
	const f = useCurrentFrame();
	const t = f / FPS - OFF;
	let cur: {w: string; s: number} | null = null;
	let li = 0;
	for (const s of sc) {
		if (t < s.start - 0.05 || t > s.end + 0.15) continue;
		for (const w of s.words) if (t >= w.s - 0.03) {cur = w; li = s.i;}
	}
	if (!cur) return null;
	let word = cur.w.replace(/^[¿¡]+/, '');
	let s0 = cur.s;
	for (const [line, first, num] of NUMS) {
		if (li !== line) continue;
		const ws = sc[line - 1].words;
		const k0 = ws.findIndex((w) => w.w.toLowerCase().startsWith(first));
		const k1 = ws.findIndex((w, k) => k > k0 && /ocho|veinte/.test(w.w.toLowerCase()));
		const k = ws.findIndex((w) => w === cur);
		if (k >= k0 && k <= k1) {word = num + (ws[k1].w.endsWith(',') ? ',' : ''); s0 = ws[k0].s;}
	}
	const local = f - at(s0 + OFF);
	const k = interpolate(local, [0, 2, 5], [0.82, 1.07, 1], cl);
	return (
		<AbsoluteFill style={{pointerEvents: 'none'}}>
			<div style={{position: 'absolute', top: 1250, width: 1080, textAlign: 'center', transform: `scale(${k})`}}>
				<span style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 72, color: '#fff', WebkitTextStroke: '13px #000', paintOrder: 'stroke fill', textShadow: '0 6px 0 rgba(0,0,0,0.45)'}}>{word}</span>
			</div>
		</AbsoluteFill>
	);
};

const Semaforo: React.FC = () => (
	<AbsoluteFill style={{background: '#000'}}>
		{plan.shots.map((s, i) => {
			const from = at(s.t0), to = i + 1 < plan.shots.length ? at(plan.shots[i + 1].t0) : END;
			const C = COMP[s.name];
			return <Sequence key={s.name} from={from} durationInFrames={to - from} name={s.name}><C dur={to - from} t0={from} /></Sequence>;
		})}
		<Captions />
		<Sequence from={Math.round(OFF * FPS)}><Audio src={staticFile('semaforo/voz.wav')} /></Sequence>
		<Audio src={staticFile('semaforo/sfx.wav')} />
	</AbsoluteFill>
);

export const SemaforoRoot: React.FC = () => <Composition id="Semaforo" component={Semaforo} durationInFrames={END} fps={FPS} width={1080} height={1920} />;
export {T0};
