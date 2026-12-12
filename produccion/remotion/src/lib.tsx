import React from 'react';
import {AbsoluteFill, Img, interpolate, Easing, staticFile, useCurrentFrame, useVideoConfig, spring} from 'remotion';
import timing from './timing.json';
import {INK, Defs} from './rig';

export const FPS = 30;
export const W = 1080, H = 1920;
export type Scene = (typeof timing.scenes)[number];
export const SCENES = timing.scenes;
export const TOTAL = timing.total;

export const sceneStartF = (i: number) => Math.round(SCENES[i - 1].start * FPS);
export const sceneEndF = (i: number) => (i < SCENES.length ? sceneStartF(i + 1) : Math.ceil((TOTAL + 0.8) * FPS));
/** frame local (dentro de la escena i) en que empieza la palabra k */
export const wf = (i: number, k: number) => Math.round((SCENES[i - 1].words[k].s - SCENES[i - 1].start) * FPS);

export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const ease = (f: number, a: number, b: number, from = 0, to = 1, e = Easing.inOut(Easing.cubic)) =>
	interpolate(f, [a, b], [from, to], {...clamp, easing: e});
export const pop = (f: number, at: number, fps = FPS, damping = 11) =>
	f < at ? 0 : spring({frame: f - at, fps, config: {damping, stiffness: 180, mass: 0.6}});
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
/** interpolación de poses [ángulo, flexión] */
export const poseAt = (f: number, keys: [number, [number, number]][]): [number, number] => {
	if (f <= keys[0][0]) return keys[0][1];
	for (let i = 0; i < keys.length - 1; i++) {
		const [fa, pa] = keys[i], [fb, pb] = keys[i + 1];
		if (f <= fb) {
			const t = Easing.inOut(Easing.cubic)((f - fa) / Math.max(1, fb - fa));
			return [lerp(pa[0], pb[0], t), lerp(pa[1], pb[1], t)];
		}
	}
	return keys[keys.length - 1][1];
};
export const valAt = (f: number, keys: [number, number][]) => {
	if (f <= keys[0][0]) return keys[0][1];
	for (let i = 0; i < keys.length - 1; i++) {
		const [fa, a] = keys[i], [fb, b] = keys[i + 1];
		if (f <= fb) return lerp(a, b, Easing.inOut(Easing.cubic)((f - fa) / Math.max(1, fb - fa)));
	}
	return keys[keys.length - 1][1];
};

// ---------- Fondo con Ken Burns + gradación de color ----------
export const Bg: React.FC<{src: string; zoom?: [number, number]; pan?: [number, number]; panY?: [number, number]; blur?: number; tint?: string; dur: number; brightness?: number}> = ({src, zoom = [1.05, 1.12], pan = [0, 0], panY = [0, 0], blur = 0, tint, dur, brightness = 1}) => {
	const f = useCurrentFrame();
	const t = ease(f, 0, dur, 0, 1, Easing.inOut(Easing.sin));
	const z = lerp(zoom[0], zoom[1], t);
	return (
		<AbsoluteFill style={{overflow: 'hidden'}}>
			<Img src={staticFile(src)} style={{width: W, height: H, objectFit: 'cover', transform: `translate(${lerp(pan[0], pan[1], t)}px, ${lerp(panY[0], panY[1], t)}px) scale(${z})`, filter: `blur(${blur}px) brightness(${brightness}) saturate(1.08)`}} />
			{tint && <AbsoluteFill style={{background: tint, mixBlendMode: 'multiply'}} />}
		</AbsoluteFill>
	);
};

export const Vignette: React.FC<{strength?: number}> = ({strength = 0.55}) => (
	<AbsoluteFill style={{background: `radial-gradient(ellipse 75% 60% at 50% 48%, rgba(0,0,0,0) 55%, rgba(0,0,0,${strength}) 100%)`, pointerEvents: 'none'}} />
);

/** grano de película animado: da textura "cine" y evita banding */
export const Grain: React.FC = () => {
	const f = useCurrentFrame();
	return (
		<AbsoluteFill style={{opacity: 0.07, mixBlendMode: 'overlay', pointerEvents: 'none'}}>
			<svg width={W} height={H}>
				<filter id="grainf"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={f % 12} /></filter>
				<rect width={W} height={H} filter="url(#grainf)" />
			</svg>
		</AbsoluteFill>
	);
};

/** capa SVG de personajes con cámara (zoom en un punto + temblor) */
export const Stage: React.FC<{children: React.ReactNode; zoom?: number; cx?: number; cy?: number; shake?: number; punch?: boolean}> = ({children, zoom = 1, cx = W / 2, cy = H * 0.6, shake = 0, punch = true}) => {
	const f = useCurrentFrame();
	const p = punch ? 1 + 0.07 * (1 - ease(f, 0, 7, 0, 1, Easing.out(Easing.cubic))) : 1;
	const z = zoom * p;
	const sx = shake ? Math.sin(f * 2.1) * shake + Math.sin(f * 3.7) * shake * 0.5 : 0;
	const sy = shake ? Math.cos(f * 2.7) * shake : 0;
	return (
		<AbsoluteFill style={{transform: `translate(${sx}px, ${sy}px) translate(${cx}px, ${cy}px) scale(${z}) translate(${-cx}px, ${-cy}px)`}}>
			{children}
		</AbsoluteFill>
	);
};

// ---------- Subtítulos palabra por palabra ----------
const HIGHLIGHT = new Set(['bacterias', 'bicho', 'bicho?', 'bicho,', 'nada.', 'bebió.', 'razón.', 'estrés.', 'nobel.', 'helicobacter', 'pylori,', 'espacial.', 'inflamado', 'rechazaron', 'negaron', 'nadie', 'antibióticos...', 'millones', 'premio', 'vaso', 'vaso...', 'ácido,', 'ácido']);
export const Captions: React.FC = () => {
	const f = useCurrentFrame();
	const t = f / FPS;
	let cur: {w: string; s: number; e: number} | null = null;
	for (const s of SCENES) {
		if (t < s.start - 0.05 || t > s.end + 0.12) continue;
		for (const w of s.words) if (t >= w.s - 0.02) cur = w;
	}
	if (!cur) return null;
	const local = f - Math.round(cur.s * FPS);
	const sc = interpolate(local, [0, 3, 6], [0.7, 1.12, 1], clamp);
	const word = cur.w.replace(/[¿?¡!.,:;…]+/g, '').replace(/\.\.\./g, '');
	const hl = HIGHLIGHT.has(cur.w.toLowerCase());
	return (
		<AbsoluteFill style={{justifyContent: 'flex-start', alignItems: 'center', pointerEvents: 'none'}}>
			<div style={{position: 'absolute', top: 1400, width: W, textAlign: 'center', transform: `scale(${sc})`}}>
				<span style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 118, letterSpacing: -1, color: hl ? '#ffe14d' : '#ffffff', WebkitTextStroke: '20px #000', paintOrder: 'stroke fill', textShadow: '0 10px 0 rgba(0,0,0,0.55)', textTransform: 'uppercase'}}>{word}</span>
			</div>
		</AbsoluteFill>
	);
};

// ---------- Objetos (props) ----------
export const Glass: React.FC<{f: number; fill?: number; tilt?: number; glow?: boolean; s?: number}> = ({f, fill = 0.75, tilt = 0, glow = true, s = 1}) => {
	const h = 120, w = 74, top = -h;
	const ly = top + h * (1 - fill);
	return (
		<g transform={`rotate(${tilt}) scale(${s}) translate(0 30)`}>
			{glow && fill > 0.05 && <ellipse cx={0} cy={ly + (h * fill) / 2} rx={70} ry={80} fill="#7dff4f" opacity={0.25 + 0.08 * Math.sin(f * 0.3)} filter="url(#glow)" />}
			<clipPath id={`gl${Math.round(tilt)}`}><path d={`M ${-w / 2} ${top} L ${w / 2} ${top} L ${w / 2 - 8} 0 L ${-w / 2 + 8} 0 Z`} /></clipPath>
			<g clipPath={`url(#gl${Math.round(tilt)})`}>
				<rect x={-60} y={ly} width={120} height={200} fill="#5ee03a" transform={`rotate(${-tilt} 0 ${ly})`} />
				{fill > 0.05 && [0, 1, 2, 3, 4].map((i) => {
					const by = ((f * 2.2 + i * 31) % (h * fill)) ;
					return <circle key={i} cx={-22 + i * 11} cy={-by} r={3 + (i % 3)} fill="#c9ffb0" opacity={0.85} />;
				})}
			</g>
			<path d={`M ${-w / 2} ${top} L ${w / 2} ${top} L ${w / 2 - 8} 0 L ${-w / 2 + 8} 0 Z`} fill="rgba(220,240,255,0.18)" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
			<line x1={-w / 2 + 12} y1={top + 14} x2={-w / 2 + 18} y2={-14} stroke="#fff" strokeWidth={5} opacity={0.7} strokeLinecap="round" />
		</g>
	);
};

export const Paper: React.FC<{stamp?: number; doodle?: number; w?: number}> = ({stamp = 0, doodle = 0, w = 1}) => (
	<g transform={`scale(${w})`}>
		<rect x={-70} y={-95} width={140} height={180} rx={6} fill="#fbf7ea" stroke={INK} strokeWidth={6} />
		{[0, 1, 2, 3, 4].map((i) => <line key={i} x1={-48} y1={-60 + i * 24} x2={i === 4 ? 10 : 48} y2={-60 + i * 24} stroke="#9aa3ad" strokeWidth={5} strokeLinecap="round" />)}
		{doodle > 0 && <g transform={`translate(0 20) scale(${doodle})`}><Bacterium f={0} s={0.42} /></g>}
		{stamp > 0 && (
			<g transform={`rotate(-16) scale(${1 + 1.5 * (1 - stamp)})`} opacity={stamp}>
				<rect x={-82} y={-26} width={164} height={52} rx={6} fill="none" stroke="#d62828" strokeWidth={7} />
				<text x={0} y={14} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={34} fill="#d62828">RECHAZADO</text>
			</g>
		)}
	</g>
);

/** bacteria H. pylori caricaturizada: cuerpo en espiral + flagelos */
export const Bacterium: React.FC<{f: number; s?: number; mood?: 'happy' | 'evil' | 'smug'; helmet?: number; hue?: string}> = ({f, s = 1, mood = 'evil', helmet = 0, hue = '#8be04e'}) => {
	const wig = Math.sin(f * 0.35);
	const tail = (dy: number, ph: number) => {
		let d = `M -95 ${dy}`;
		for (let i = 1; i <= 6; i++) d += ` Q ${-95 - i * 22 + 11} ${dy + Math.sin(f * 0.5 + i + ph) * 16} ${-95 - i * 22} ${dy + Math.sin(f * 0.5 + i + ph + 0.5) * 6}`;
		return <path d={d} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />;
	};
	return (
		<g transform={`scale(${s}) rotate(${wig * 4})`}>
			{tail(-14, 0)}{tail(10, 1.6)}{tail(30, 3)}
			<path d={`M -100 0 C -90 -60, -40 -62, -20 -30 C 0 0, 30 -62, 60 -40 C 90 -20, 110 10, 100 30 C 80 70, 30 60, 10 30 C -10 0, -50 70, -80 50 C -110 30, -105 10, -100 0 Z`} fill={hue} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
			<path d="M -70 -10 C -60 -30 -40 -30 -34 -16" stroke="#d4ff9e" strokeWidth={6} fill="none" strokeLinecap="round" opacity={0.8} />
			{/* cara */}
			<circle cx={34} cy={-8} r={13} fill="#fff" stroke={INK} strokeWidth={4} />
			<circle cx={66} cy={-2} r={13} fill="#fff" stroke={INK} strokeWidth={4} />
			<circle cx={37} cy={-6} r={6} fill={INK} /><circle cx={69} cy={0} r={6} fill={INK} />
			{mood === 'evil' && <g stroke={INK} strokeWidth={6} strokeLinecap="round"><line x1={20} y1={-30} x2={44} y2={-20} /><line x1={80} y1={-18} x2={58} y2={-16} /></g>}
			{mood === 'evil' && <path d="M 34 20 Q 52 34 74 18" stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />}
			{mood === 'happy' && <path d="M 34 18 Q 52 38 74 16 Z" fill={INK} />}
			{mood === 'smug' && <path d="M 36 22 Q 58 28 76 10" stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />}
			{helmet > 0 && (
				<g opacity={helmet} transform={`scale(${0.6 + 0.4 * helmet})`}>
					<circle cx={0} cy={6} r={150} fill="rgba(160,220,255,0.18)" stroke="#e8f6ff" strokeWidth={8} />
					<path d="M -110 -60 A 130 130 0 0 1 -30 -128" stroke="#fff" strokeWidth={12} fill="none" strokeLinecap="round" opacity={0.85} />
					<circle cx={90} cy={-80} r={10} fill="#fff" opacity={0.8} />
				</g>
			)}
		</g>
	);
};

export const Confetti: React.FC<{f: number; start: number; n?: number; seed?: number; originY?: number}> = ({f, start, n = 70, seed = 3, originY = -50}) => {
	if (f < start) return null;
	const t = f - start;
	const cols = ['#ffd23f', '#ff4d6d', '#3ddc97', '#4cc9f0', '#ffffff', '#f77f00'];
	return (
		<g>
			{Array.from({length: n}).map((_, i) => {
				const r = Math.sin(i * 91.7 + seed) * 43758.5453, rr = r - Math.floor(r);
				const r2 = Math.sin(i * 12.9 + seed * 7) * 24634.6345, rr2 = r2 - Math.floor(r2);
				const x = rr * W + Math.sin(t * 0.1 + i) * 40;
				const y = originY + t * (9 + rr2 * 9) - (rr2 * 300);
				const rot = t * (6 + rr * 10) + i * 40;
				return <rect key={i} x={x} y={y} width={18} height={10 + 8 * Math.abs(Math.sin(rot / 30))} fill={cols[i % cols.length]} transform={`rotate(${rot} ${x} ${y})`} />;
			})}
		</g>
	);
};

export const Sparkle: React.FC<{x: number; y: number; f: number; at: number; s?: number}> = ({x, y, f, at, s = 1}) => {
	const p = pop(f, at);
	if (p <= 0) return null;
	const k = s * p * (1 + 0.15 * Math.sin((f - at) * 0.5));
	return (
		<g transform={`translate(${x} ${y}) scale(${k}) rotate(${(f - at) * 3})`}>
			<path d="M 0 -40 Q 6 -6 40 0 Q 6 6 0 40 Q -6 6 -40 0 Q -6 -6 0 -40 Z" fill="#fff6a8" stroke={INK} strokeWidth={4} />
		</g>
	);
};

/** cartel con texto que entra con rebote */
export const Tag: React.FC<{text: string; x: number; y: number; f: number; at: number; bg?: string; color?: string; rot?: number; size?: number}> = ({text, x, y, f, at, bg = '#ffd23f', color = INK, rot = -4, size = 64}) => {
	const p = pop(f, at, FPS, 9);
	if (p <= 0) return null;
	const w = text.length * size * 0.68 + 60;
	return (
		<g transform={`translate(${x} ${y}) rotate(${rot}) scale(${p})`}>
			<rect x={-w / 2 + 8} y={-size * 0.8 + 10} width={w} height={size * 1.6} rx={18} fill="rgba(0,0,0,0.35)" />
			<rect x={-w / 2} y={-size * 0.8} width={w} height={size * 1.6} rx={18} fill={bg} stroke={INK} strokeWidth={7} />
			<text x={0} y={size * 0.36} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={size} fill={color}>{text}</text>
		</g>
	);
};

export const SvgLayer: React.FC<{children: React.ReactNode}> = ({children}) => (
	<svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', inset: 0, overflow: 'visible'}}><Defs />{children}</svg>
);

export const useLocal = () => {
	const f = useCurrentFrame();
	const {durationInFrames} = useVideoConfig();
	return {f, dur: durationInFrames};
};
