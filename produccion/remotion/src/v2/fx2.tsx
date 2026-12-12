import React from 'react';
import {interpolate, spring, Easing} from 'remotion';
import {INK} from './rig2';

export const FPS = 30;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const pop = (f: number, at: number, damping = 11) => (f < at ? 0 : spring({frame: f - at, fps: FPS, config: {damping, stiffness: 180, mass: 0.6}}));
export const ease = (f: number, a: number, b: number, from = 0, to = 1, e = Easing.inOut(Easing.cubic)) => interpolate(f, [a, b], [from, to], {...cl, easing: e});
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const poseAt = (f: number, keys: [number, [number, number]][]): [number, number] => {
	if (f <= keys[0][0]) return keys[0][1];
	for (let i = 0; i < keys.length - 1; i++) {
		const [fa, pa] = keys[i], [fb, pb] = keys[i + 1];
		if (f <= fb) { const t = Easing.inOut(Easing.cubic)((f - fa) / Math.max(1, fb - fa)); return [lerp(pa[0], pb[0], t), lerp(pa[1], pb[1], t)]; }
	}
	return keys[keys.length - 1][1];
};
export const valAt = (f: number, keys: [number, number][]) => {
	if (f <= keys[0][0]) return keys[0][1];
	for (let i = 0; i < keys.length - 1; i++) { const [fa, a] = keys[i], [fb, b] = keys[i + 1]; if (f <= fb) return lerp(a, b, Easing.inOut(Easing.cubic)((f - fa) / Math.max(1, fb - fa))); }
	return keys[keys.length - 1][1];
};
const hash = (i: number, s = 1) => { const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return x - Math.floor(x); };

// ---------------- objetos en mano (coordenadas del rig) ----------------
export const Glass2D: React.FC<{f: number; fill?: number; tilt?: number; s?: number}> = ({f, fill = 0.8, tilt = 0, s = 1}) => {
	const h = 130, w = 82, top = -h, ly = top + h * (1 - fill);
	const id = `g2${Math.round(tilt * 10)}${Math.round(fill * 100)}`;
	return (
		<g transform={`rotate(${tilt}) scale(${s}) translate(0 36)`}>
			{fill > 0.05 && <ellipse cx={0} cy={ly + (h * fill) / 2} rx={80} ry={90} fill="#7dff4f" opacity={0.28 + 0.08 * Math.sin(f * 0.3)} filter="url(#glow)" />}
			<clipPath id={id}><path d={`M ${-w / 2} ${top} L ${w / 2} ${top} L ${w / 2 - 9} 0 L ${-w / 2 + 9} 0 Z`} /></clipPath>
			<g clipPath={`url(#${id})`}>
				<rect x={-70} y={ly} width={140} height={220} fill="#5ee03a" transform={`rotate(${-tilt} 0 ${ly})`} />
				<rect x={-70} y={ly} width={140} height={10} fill="#b6ff8c" transform={`rotate(${-tilt} 0 ${ly})`} />
				{fill > 0.05 && [0, 1, 2, 3, 4, 5].map((i) => <circle key={i} cx={-26 + i * 10} cy={-((f * 2.4 + i * 29) % (h * fill))} r={3 + (i % 3)} fill="#d8ffc0" opacity={0.85} />)}
				{fill > 0.05 && [0, 1, 2].map((i) => <ellipse key={'b' + i} cx={-18 + i * 18 + Math.sin(f * 0.2 + i) * 6} cy={-20 - i * 18} rx={7} ry={3} fill="#1f6b10" transform={`rotate(${f * 3 + i * 60} ${-18 + i * 18} ${-20 - i * 18})`} />)}
			</g>
			<path d={`M ${-w / 2} ${top} L ${w / 2} ${top} L ${w / 2 - 9} 0 L ${-w / 2 + 9} 0 Z`} fill="rgba(220,240,255,0.16)" stroke={INK} strokeWidth={7} strokeLinejoin="round" />
			<line x1={-w / 2 + 14} y1={top + 16} x2={-w / 2 + 20} y2={-16} stroke="#fff" strokeWidth={6} opacity={0.75} strokeLinecap="round" />
		</g>
	);
};

export const TestTube2D: React.FC<{f: number; tilt?: number; fill?: number; label?: boolean}> = ({f, tilt = 0, fill = 0.7, label}) => (
	<g transform={`rotate(${tilt})`}>
		<ellipse cx={0} cy={10} rx={34} ry={52} fill="#7dff4f" opacity={0.22 * fill + 0.05 * Math.sin(f * 0.4)} filter="url(#glow)" />
		<clipPath id={`tt${Math.round(tilt)}`}><rect x={-15} y={-64} width={30} height={118} rx={15} /></clipPath>
		<rect x={-34} y={54 - 118 * fill} width={68} height={130} fill="#5ee03a" clipPath={`url(#tt${Math.round(tilt)})`} />
		<rect x={-15} y={-64} width={30} height={118} rx={15} fill="rgba(220,240,255,0.2)" stroke={INK} strokeWidth={6} />
		<rect x={-20} y={-76} width={40} height={16} rx={4} fill="#c0392b" stroke={INK} strokeWidth={4} />
		{label && <g><rect x={20} y={-30} width={120} height={40} rx={6} fill="#fffbe8" stroke={INK} strokeWidth={4} transform="rotate(8 20 -30)" /><text x={80} y={-2} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={20} fill={INK} transform="rotate(8 20 -30)">PACIENTE</text></g>}
	</g>
);

export const Paper2D: React.FC<{title?: string; stamp?: number; stampText?: string; doodle?: number; f?: number}> = ({title, stamp = 0, stampText = 'RECHAZADO', doodle = 0, f = 0}) => (
	<g>
		<rect x={-80} y={-104} width={168} height={216} rx={6} fill="rgba(0,0,0,0.25)" />
		<rect x={-84} y={-108} width={168} height={216} rx={6} fill="#fbf7ea" stroke={INK} strokeWidth={6} />
		{title && <text x={0} y={-70} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={22} fill={INK}>{title}</text>}
		{[0, 1, 2, 3, 4, 5].map((i) => <line key={i} x1={-60} y1={-40 + i * 24} x2={i === 5 ? 10 : 60} y2={-40 + i * 24} stroke="#9aa3ad" strokeWidth={5} strokeLinecap="round" />)}
		{doodle > 0 && <g transform={`translate(0 20) scale(${0.5 * doodle})`}><BacteriumMini f={f} /></g>}
		{stamp > 0 && (
			<g transform={`rotate(-18) scale(${1 + 1.6 * (1 - stamp)})`} opacity={Math.min(1, stamp * 1.4)}>
				<rect x={-100} y={-30} width={200} height={60} rx={8} fill="rgba(214,40,40,0.08)" stroke="#d62828" strokeWidth={8} />
				<text x={0} y={16} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={stampText.length > 9 ? 34 : 40} fill="#d62828">{stampText}</text>
			</g>
		)}
	</g>
);

export const BacteriumMini: React.FC<{f: number}> = ({f}) => (
	<g>
		{[-14, 10, 30].map((dy, k) => <path key={k} d={`M -95 ${dy} q -20 ${Math.sin(f * 0.5 + k) * 14} -40 0 t -40 0`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />)}
		<path d="M -100 0 C -90 -60, -40 -62, -20 -30 C 0 0, 30 -62, 60 -40 C 90 -20, 110 10, 100 30 C 80 70, 30 60, 10 30 C -10 0, -50 70, -80 50 C -110 30, -105 10, -100 0 Z" fill="#8be04e" stroke={INK} strokeWidth={7} />
		<circle cx={36} cy={-6} r={12} fill="#fff" stroke={INK} strokeWidth={4} /><circle cx={66} cy={0} r={12} fill="#fff" stroke={INK} strokeWidth={4} />
		<circle cx={38} cy={-4} r={5} fill={INK} /><circle cx={68} cy={2} r={5} fill={INK} />
		<path d="M 34 20 Q 52 34 74 18" stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />
	</g>
);

export const Pill: React.FC = () => (
	<g transform="rotate(-30)"><rect x={-30} y={-14} width={60} height={28} rx={14} fill="#fff" stroke={INK} strokeWidth={5} /><path d="M 0 -14 L 16 -14 A 14 14 0 0 1 16 14 L 0 14 Z" fill="#e63946" stroke={INK} strokeWidth={5} /></g>
);
export const RollingPin: React.FC = () => (
	<g transform="rotate(-50)"><rect x={-90} y={-20} width={180} height={40} rx={18} fill="#d9a25a" stroke={INK} strokeWidth={6} /><rect x={-130} y={-8} width={44} height={16} rx={8} fill="#b07a3a" stroke={INK} strokeWidth={5} /><rect x={86} y={-8} width={44} height={16} rx={8} fill="#b07a3a" stroke={INK} strokeWidth={5} /><line x1={-60} y1={-8} x2={50} y2={-8} stroke="#fff3d6" strokeWidth={5} strokeLinecap="round" /></g>
);
export const Eraser: React.FC = () => (
	<g><rect x={-60} y={-24} width={120} height={48} rx={8} fill="#b07a3a" stroke={INK} strokeWidth={6} /><rect x={-60} y={10} width={120} height={18} rx={4} fill="#f2ead2" stroke={INK} strokeWidth={5} /></g>
);
export const Stamp: React.FC = () => (
	<g><rect x={-18} y={-150} width={36} height={110} rx={14} fill="#8a5a36" stroke={INK} strokeWidth={6} /><ellipse cx={0} cy={-150} rx={34} ry={26} fill="#8a5a36" stroke={INK} strokeWidth={6} /><rect x={-70} y={-44} width={140} height={34} rx={6} fill="#3a2a22" stroke={INK} strokeWidth={6} /><rect x={-66} y={-12} width={132} height={14} fill="#d62828" stroke={INK} strokeWidth={4} /></g>
);
export const Bucket: React.FC<{s: number}> = ({s}) => (
	<g transform={`scale(${s})`}>
		<path d="M -90 -150 L 90 -150 L 70 0 L -70 0 Z" fill="#7a8a99" stroke={INK} strokeWidth={8} strokeLinejoin="round" />
		<ellipse cx={0} cy={-150} rx={90} ry={20} fill="#3a4a2a" stroke={INK} strokeWidth={7} />
		<ellipse cx={0} cy={-148} rx={70} ry={12} fill="#7bd04a" />
		<path d="M -86 -146 Q 0 -260 86 -146" stroke={INK} strokeWidth={6} fill="none" />
		<line x1={-60} y1={-110} x2={-50} y2={-20} stroke="#fff" strokeWidth={6} opacity={0.4} />
	</g>
);
export const Plate: React.FC<{s: number}> = ({s}) => (
	<g transform={`scale(${s})`}>
		<ellipse cx={0} cy={0} rx={110} ry={30} fill="#fff" stroke={INK} strokeWidth={7} />
		<ellipse cx={0} cy={-2} rx={78} ry={18} fill="#eeeae0" />
		<path d="M -60 -10 Q -48 -50 0 -42 Q 48 -50 60 -10 Z" fill="#e9a84c" stroke={INK} strokeWidth={6} />
		<path d="M -54 -18 L 54 -18" stroke="#5aa13a" strokeWidth={8} />
		<path d="M -30 -50 q 6 -18 0 -30 M 0 -54 q 6 -18 0 -30 M 30 -50 q 6 -18 0 -30" stroke="#ccc" strokeWidth={5} fill="none" opacity={0.7} />
	</g>
);

// ---------------- efectos ----------------
export const SpeedLines: React.FC<{f: number; cx: number; cy: number; op?: number; color?: string}> = ({f, cx, cy, op = 1, color = '#fff'}) => (
	<g opacity={op}>
		{Array.from({length: 46}).map((_, i) => {
			const a = (i / 46) * Math.PI * 2 + hash(i) * 0.1;
			const r0 = 380 + hash(i, f % 5) * 220, r1 = r0 + 500 + hash(i + 3) * 400;
			const w = 4 + hash(i, 2) * 10;
			return <path key={i} d={`M ${cx + Math.cos(a) * r0} ${cy + Math.sin(a) * r0} L ${cx + Math.cos(a + 0.012) * r1} ${cy + Math.sin(a + 0.012) * r1} L ${cx + Math.cos(a - 0.012) * r1} ${cy + Math.sin(a - 0.012) * r1} Z`} fill={color} opacity={0.5 + hash(i, f % 3) * 0.5} strokeWidth={w} />;
		})}
	</g>
);
export const Shockwave: React.FC<{f: number; at: number; cx: number; cy: number; color?: string}> = ({f, at, cx, cy, color = '#8dff5a'}) => {
	if (f < at) return null;
	const t = f - at;
	const r = interpolate(t, [0, 14], [40, 1100], {...cl, easing: Easing.out(Easing.cubic)});
	const o = interpolate(t, [0, 14], [0.9, 0], cl);
	return <g><circle cx={cx} cy={cy} r={r} fill="none" stroke={color} strokeWidth={60 * o + 6} opacity={o} filter="url(#glow)" /><circle cx={cx} cy={cy} r={r * 0.6} fill="none" stroke="#fff" strokeWidth={14 * o} opacity={o} /></g>;
};
export const Flash: React.FC<{f: number; at: number; color?: string; len?: number}> = ({f, at, color = '#fff', len = 8}) => {
	if (f < at || f > at + len) return null;
	return <rect x={0} y={0} width={1080} height={1920} fill={color} opacity={interpolate(f - at, [0, len], [0.85, 0], cl)} />;
};
export const Steam: React.FC<{f: number; x: number; y: number; s: number}> = ({f, x, y, s}) => (
	<g>
		{[-1, 1].map((side) => [0, 1, 2].map((k) => {
			const t = (f * 1.6 + k * 12) % 36;
			return <circle key={`${side}${k}`} cx={x + side * (60 + t * 2.4) * s} cy={y - t * 6 * s} r={(18 + t * 1.6) * s} fill="#ffffff" opacity={interpolate(t, [0, 6, 36], [0, 0.85, 0])} stroke={INK} strokeWidth={3} />;
		}))}
	</g>
);
export const Sweat: React.FC<{f: number; x: number; y: number; s: number}> = ({f, x, y, s}) => (
	<g>{[0, 1].map((i) => { const t = (f + i * 13) % 26; return <path key={i} d="M 0 0 Q -11 20 0 29 Q 11 20 0 0 Z" fill="#8fd3ff" stroke={INK} strokeWidth={3} transform={`translate(${x + (i * 70 - 35) * s} ${y + t * 4 * s}) scale(${1.6 * s})`} opacity={interpolate(t, [0, 4, 20, 26], [0, 1, 1, 0])} />; })}</g>
);
export const RainCloud: React.FC<{f: number; x: number; y: number; s: number; at: number}> = ({f, x, y, s, at}) => {
	if (f < at) return null;
	const k = pop(f, at, 14);
	return (
		<g transform={`translate(${x} ${y}) scale(${s * k})`}>
			{Array.from({length: 12}).map((_, i) => { const yy = ((f - at) * 16 + i * 37) % 300; return <line key={i} x1={-120 + i * 22} y1={60 + yy} x2={-126 + i * 22} y2={90 + yy} stroke="#8fbaff" strokeWidth={7} strokeLinecap="round" />; })}
			<path d="M -160 40 Q -180 -24 -106 -34 Q -86 -98 -10 -76 Q 44 -118 96 -64 Q 170 -64 160 0 Q 190 42 138 64 L -128 64 Q -180 64 -160 40 Z" fill="#7d8697" stroke={INK} strokeWidth={9} />
			<path d="M -90 -30 Q -60 -60 -20 -50" stroke="#a9b2c2" strokeWidth={10} fill="none" strokeLinecap="round" />
		</g>
	);
};
export const Sparkle: React.FC<{x: number; y: number; f: number; at: number; s?: number}> = ({x, y, f, at, s = 1}) => {
	const p = pop(f, at); if (p <= 0) return null;
	const k = s * p * (1 + 0.15 * Math.sin((f - at) * 0.5));
	return <g transform={`translate(${x} ${y}) scale(${k}) rotate(${(f - at) * 3})`}><path d="M 0 -44 Q 7 -7 44 0 Q 7 7 0 44 Q -7 7 -44 0 Q -7 -7 0 -44 Z" fill="#fff6a8" stroke={INK} strokeWidth={4} /></g>;
};
export const FloatText: React.FC<{f: number; at: number; text: string; x: number; y: number; size?: number; color?: string; rot?: number; life?: number}> = ({f, at, text, x, y, size = 100, color = '#fff', rot = 0, life = 40}) => {
	if (f < at) return null;
	const t = f - at;
	const sc = interpolate(t, [0, 4, 8], [0.3, 1.2, 1], cl);
	return <text x={x} y={y - t * 4} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={size} fill={color} stroke={INK} strokeWidth={size * 0.14} paintOrder="stroke" opacity={interpolate(t, [0, 3, life - 8, life], [0, 1, 1, 0], cl)} transform={`rotate(${rot} ${x} ${y - t * 4}) scale(${sc})`} style={{transformOrigin: `${x}px ${y - t * 4}px`, transformBox: 'view-box'}}>{text}</text>;
};
/** etiqueta discreta (calendario / título) */
export const Label: React.FC<{text: string; f: number; at: number; x?: number; y?: number; bg?: string; size?: number; rot?: number; out?: number}> = ({text, f, at, x = 540, y = 300, bg = '#fffdf5', size = 54, rot = -3, out}) => {
	const p = pop(f, at, 10); if (p <= 0) return null;
	const o = out !== undefined ? interpolate(f, [out, out + 6], [1, 0], cl) : 1;
	const w = text.length * size * 0.66 + 70;
	return (
		<g transform={`translate(${x} ${y}) rotate(${rot}) scale(${p})`} opacity={o}>
			<rect x={-w / 2 + 8} y={-size * 0.78 + 12} width={w} height={size * 1.56} rx={20} fill="rgba(0,0,0,0.35)" />
			<rect x={-w / 2} y={-size * 0.78} width={w} height={size * 1.56} rx={20} fill={bg} stroke={INK} strokeWidth={7} />
			<text x={0} y={size * 0.36} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={size} fill={INK}>{text}</text>
		</g>
	);
};
export const Rays: React.FC<{f: number; cx: number; cy: number; op?: number; color?: string}> = ({f, cx, cy, op = 0.35, color = '#ffd76a'}) => (
	<g opacity={op}>
		{Array.from({length: 18}).map((_, i) => { const a = (i / 18) * Math.PI * 2 + f * 0.01; const b = a + 0.09; return <path key={i} d={`M ${cx} ${cy} L ${cx + Math.cos(a) * 1600} ${cy + Math.sin(a) * 1600} L ${cx + Math.cos(b) * 1600} ${cy + Math.sin(b) * 1600} Z`} fill={color} />; })}
	</g>
);
export const Confetti2D: React.FC<{f: number; start: number; n?: number; seed?: number}> = ({f, start, n = 60, seed = 3}) => {
	if (f < start) return null;
	const t = f - start;
	const cols = ['#ffd23f', '#ff4d6d', '#3ddc97', '#4cc9f0', '#ffffff', '#f77f00'];
	return <g>{Array.from({length: n}).map((_, i) => { const x = hash(i, seed) * 1080 + Math.sin(t * 0.1 + i) * 40; const y = -60 + t * (11 + hash(i, seed + 1) * 10) - hash(i, seed + 2) * 400; const rot = t * (6 + hash(i) * 10) + i * 40; return <rect key={i} x={x} y={y} width={22} height={12 + 9 * Math.abs(Math.sin(rot / 30))} fill={cols[i % cols.length]} transform={`rotate(${rot} ${x} ${y})`} />; })}</g>;
};
export const DustPuff: React.FC<{f: number; at: number; x: number; y: number; s?: number}> = ({f, at, x, y, s = 1}) => {
	if (f < at || f > at + 18) return null;
	const t = f - at;
	return <g>{Array.from({length: 9}).map((_, i) => { const a = (i / 9) * Math.PI * 2; const r = (20 + t * 9) * s; return <circle key={i} cx={x + Math.cos(a) * r * 1.6} cy={y + Math.sin(a) * r * 0.5} r={(16 + t * 1.5) * s} fill="#e8dcc4" opacity={interpolate(t, [0, 18], [0.8, 0])} />; })}</g>;
};
