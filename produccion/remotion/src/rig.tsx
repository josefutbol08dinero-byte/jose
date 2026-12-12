import React from 'react';

// ---------- Personaje "Sabas esto": muñeco 2D animado por código ----------
// Origen (0,0) = centro de los pies. Arriba = y negativo. Altura ~680 px a escala 1.

export const INK = '#24170f';
export type Expr =
	| 'neutral' | 'determined' | 'laugh' | 'smug' | 'sad' | 'sick' | 'happy' | 'shock' | 'skeptic' | 'angry';
export type Hair = 'messy' | 'grey' | 'bald' | 'side' | 'none';
export type Arm = [number, number]; // [ángulo hombro, flexión codo] en grados. 0 = brazo colgando.

export type CharProps = {
	x: number; y: number; s?: number; flip?: boolean;
	frame: number;
	coat?: string; shirt?: string; hair?: Hair; hairColor?: string;
	mustache?: boolean; glasses?: boolean; bowtie?: boolean; tie?: string; stethoscope?: boolean;
	headTint?: string; expr?: Expr; talk?: boolean; look?: number; // look: -1..1 desplaza pupilas
	armL?: Arm; armR?: Arm; walk?: number; // walk: fase de caminata (0 = quieto)
	bob?: number; bobSpeed?: number; tilt?: number; headTilt?: number;
	handR?: React.ReactNode; handL?: React.ReactNode; medal?: boolean; seed?: number;
	shadow?: number;
};

const SH_Y = -400, SH_X = 64, UP = 92, LOW = 88, HEAD_Y = -560, R = 118;
const rad = (d: number) => (d * Math.PI) / 180;

export function armPoints(side: 1 | -1, a: Arm) {
	const sx = SH_X * side, sy = SH_Y;
	const a1 = rad(a[0]);
	const ex = sx + Math.sin(a1) * UP * side, ey = sy + Math.cos(a1) * UP;
	const a2 = rad(a[0] + a[1]);
	const hx = ex + Math.sin(a2) * LOW * side, hy = ey + Math.cos(a2) * LOW;
	return {sx, sy, ex, ey, hx, hy, handAngle: a[0] + a[1]};
}

function blinkAmount(frame: number, seed: number) {
	const period = 95 + (seed % 5) * 17;
	const t = (frame + seed * 13) % period;
	return t < 3 ? [0.15, 0.05, 0.4][t] : 1; // 1 = ojo abierto
}

const Face: React.FC<{expr: Expr; frame: number; talk?: boolean; look: number; seed: number; glasses?: boolean}> = ({expr, frame, talk, look, seed, glasses}) => {
	const open = blinkAmount(frame, seed);
	const ex = 40, ey = HEAD_Y + 2;
	const px = look * 7;
	const eye = (side: number) => {
		const cx = side * ex + px;
		if (expr === 'laugh' || expr === 'happy')
			return <path d={`M ${cx - 15} ${ey + 4} Q ${cx} ${ey - 14} ${cx + 15} ${ey + 4}`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />;
		if (expr === 'shock')
			return <g><circle cx={side * ex} cy={ey} r={19} fill="#fff" stroke={INK} strokeWidth={5} /><circle cx={cx} cy={ey} r={7} fill={INK} /></g>;
		return <ellipse cx={cx} cy={ey} rx={10} ry={11 * open} fill={INK} />;
	};
	const brow = (side: number) => {
		// ángulo positivo = extremo interior hacia abajo (enojo/determinación)
		const ang: Record<Expr, number> = {neutral: 0, determined: 18, angry: 26, laugh: -10, smug: 10, sad: -22, sick: -18, happy: -8, shock: -14, skeptic: 0};
		let a = ang[expr];
		let lift = expr === 'shock' ? -16 : 0;
		if (expr === 'skeptic') { a = side > 0 ? -16 : 14; lift = side > 0 ? -12 : 2; }
		if (expr === 'smug') { a = side > 0 ? 4 : 16; }
		const cx = side * 42, cy = HEAD_Y - 38 + lift;
		const dy = Math.tan(rad(a)) * 24;
		return <line x1={cx - side * 24} y1={cy + dy} x2={cx + side * 24} y2={cy - dy} stroke={INK} strokeWidth={10} strokeLinecap="round" />;
	};
	const my = HEAD_Y + 62;
	let mouth: React.ReactNode;
	if (talk) {
		const o = Math.max(0, Math.sin(frame * 0.9 + seed) * 0.6 + Math.sin(frame * 1.7) * 0.4);
		mouth = <ellipse cx={0} cy={my} rx={22} ry={4 + 16 * o} fill={INK} />;
	} else if (expr === 'laugh') {
		const o = 0.75 + 0.25 * Math.sin(frame * 1.4);
		mouth = <g><path d={`M -38 ${my - 10} Q 0 ${my + 52 * o} 38 ${my - 10} Z`} fill={INK} /><ellipse cx={0} cy={my + 18 * o} rx={16} ry={9 * o} fill="#e25b6a" /></g>;
	} else if (expr === 'happy') {
		mouth = <path d={`M -32 ${my - 6} Q 0 ${my + 34} 32 ${my - 6} Z`} fill={INK} />;
	} else if (expr === 'sad') {
		mouth = <path d={`M -26 ${my + 10} Q 0 ${my - 14} 26 ${my + 10}`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />;
	} else if (expr === 'sick') {
		mouth = <path d={`M -28 ${my} q 7 -8 14 0 t 14 0 t 14 0 t 14 0`} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />;
	} else if (expr === 'shock') {
		mouth = <ellipse cx={0} cy={my + 4} rx={13} ry={18} fill={INK} />;
	} else if (expr === 'smug') {
		mouth = <path d={`M -20 ${my + 2} Q 8 ${my + 10} 30 ${my - 10}`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />;
	} else if (expr === 'determined' || expr === 'angry') {
		mouth = <line x1={-22} y1={my + 2} x2={22} y2={my + 2} stroke={INK} strokeWidth={7} strokeLinecap="round" />;
	} else {
		mouth = <line x1={-16} y1={my} x2={16} y2={my} stroke={INK} strokeWidth={6} strokeLinecap="round" />;
	}
	return (
		<g>
			<ellipse cx={-72} cy={HEAD_Y + 38} rx={20} ry={12} fill="#ff7a8a" opacity={expr === 'sick' ? 0 : 0.28} />
			<ellipse cx={72} cy={HEAD_Y + 38} rx={20} ry={12} fill="#ff7a8a" opacity={expr === 'sick' ? 0 : 0.28} />
			{eye(-1)}{eye(1)}{brow(-1)}{brow(1)}
			{expr === 'sick' && <g opacity={0.5}><path d={`M -58 ${ey + 20} q 18 10 36 0`} stroke="#3c6b2a" strokeWidth={5} fill="none" /><path d={`M 22 ${ey + 20} q 18 10 36 0`} stroke="#3c6b2a" strokeWidth={5} fill="none" /></g>}
			{glasses && <g fill="none" stroke={INK} strokeWidth={6}><circle cx={-ex} cy={ey} r={28} fill="rgba(255,255,255,0.15)" /><circle cx={ex} cy={ey} r={28} fill="rgba(255,255,255,0.15)" /><line x1={-12} y1={ey} x2={12} y2={ey} /></g>}
			{mouth}
		</g>
	);
};

const HairShape: React.FC<{hair: Hair; color: string}> = ({hair, color}) => {
	const y = HEAD_Y;
	if (hair === 'messy')
		return <path d={`M -112 ${y - 30} Q -118 ${y - 120} -40 ${y - 125} L -52 ${y - 150} L -5 ${y - 128} L 15 ${y - 158} L 40 ${y - 124} L 86 ${y - 138} L 78 ${y - 104} Q 120 ${y - 80} 112 ${y - 30} Q 80 ${y - 92} 20 ${y - 84} L 32 ${y - 62} Q -30 ${y - 92} -78 ${y - 64} L -70 ${y - 88} Q -100 ${y - 70} -112 ${y - 30} Z`} fill={color} stroke={INK} strokeWidth={7} strokeLinejoin="round" />;
	if (hair === 'side')
		return <path d={`M -114 ${y - 20} Q -120 ${y - 124} 0 ${y - 122} Q 118 ${y - 120} 114 ${y - 20} Q 96 ${y - 84} 10 ${y - 82} Q -40 ${y - 96} -72 ${y - 60} Q -98 ${y - 50} -114 ${y - 20} Z`} fill={color} stroke={INK} strokeWidth={7} />;
	if (hair === 'grey')
		return <g fill={color} stroke={INK} strokeWidth={6}><path d={`M -118 ${y + 10} Q -138 ${y - 40} -100 ${y - 70} Q -92 ${y - 30} -108 ${y + 12} Z`} /><path d={`M 118 ${y + 10} Q 138 ${y - 40} 100 ${y - 70} Q 92 ${y - 30} 108 ${y + 12} Z`} /></g>;
	return null;
};

export const Character: React.FC<CharProps> = (p) => {
	const s = p.s ?? 1, seed = p.seed ?? 1, f = p.frame;
	const bob = (p.bob ?? 4) * Math.sin(f * (p.bobSpeed ?? 0.12) + seed);
	const walk = p.walk ?? 0;
	const legSwing = walk ? Math.sin(walk) * 22 : 0;
	const step = walk ? Math.abs(Math.sin(walk)) * 10 : 0;
	const aL = armPoints(-1, p.armL ?? [12, 6]);
	const aR = armPoints(1, p.armR ?? [12, 6]);
	const coat = p.coat ?? '#f4f4f0', shirt = p.shirt ?? '#9cc9ee';
	const leg = (side: number, sw: number) => {
		const hx = side * 26, hy = -238;
		const fx = side * 34 + Math.sin(rad(sw)) * 120, fy = -Math.max(0, -Math.cos(rad(sw)) * 0) + (sw ? -Math.abs(Math.sin(rad(sw))) * 18 : 0);
		return <g><line x1={hx} y1={hy} x2={fx} y2={fy} stroke={INK} strokeWidth={11} strokeLinecap="round" /><ellipse cx={fx + side * 10} cy={fy - 2} rx={22} ry={10} fill={INK} /></g>;
	};
	const armSvg = (a: ReturnType<typeof armPoints>) => (
		<g>
			<polyline points={`${a.sx},${a.sy} ${a.ex},${a.ey} ${a.hx},${a.hy}`} stroke={INK} strokeWidth={11} fill="none" strokeLinecap="round" strokeLinejoin="round" />
			<circle cx={a.hx} cy={a.hy} r={14} fill={INK} />
		</g>
	);
	return (
		<g transform={`translate(${p.x} ${p.y}) scale(${(p.flip ? -1 : 1) * s} ${s})`}>
			{/* sombra de contacto */}
			<ellipse cx={0} cy={6} rx={118} ry={20} fill="#000" opacity={p.shadow ?? 0.38} filter="url(#soft)" />
			<g transform={`translate(0 ${-Math.abs(bob) - step}) rotate(${p.tilt ?? 0} 0 -250)`}>
				{leg(-1, legSwing)}{leg(1, -legSwing)}
				{/* brazo trasero */}
				{armSvg(aL)}
				{p.handL && <g transform={`translate(${aL.hx} ${aL.hy})`}>{p.handL}</g>}
				{/* cuerpo */}
				<path d="M -70 -428 Q 0 -446 70 -428 Q 100 -330 78 -244 Q 0 -218 -78 -244 Q -100 -330 -70 -428 Z" fill={coat} stroke={INK} strokeWidth={9} strokeLinejoin="round" />
				<path d="M -34 -436 L 0 -372 L 34 -436 Z" fill={shirt} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
				{p.tie && <path d="M -8 -410 L 8 -410 L 12 -330 L 0 -312 L -12 -330 Z" fill={p.tie} stroke={INK} strokeWidth={5} />}
				{p.bowtie && <path d="M -30 -424 L -4 -412 L -4 -402 L -30 -392 Z M 30 -424 L 4 -412 L 4 -402 L 30 -392 Z" fill={INK} />}
				<line x1={0} y1={-372} x2={0} y2={-236} stroke={INK} strokeWidth={4} opacity={0.5} />
				{p.stethoscope && <path d="M -40 -430 Q -60 -340 -10 -320 Q 30 -310 40 -360" stroke="#333" strokeWidth={6} fill="none" />}
				{p.medal && <g><path d="M -26 -432 L 0 -356 L 26 -432" stroke="#c0392b" strokeWidth={14} fill="none" /><circle cx={0} cy={-340} r={30} fill="#f6c343" stroke="#a87a10" strokeWidth={6} /><circle cx={0} cy={-340} r={17} fill="none" stroke="#a87a10" strokeWidth={3} /></g>}
				{/* cabeza */}
				<g transform={`rotate(${p.headTilt ?? 0} 0 -440)`}>
					<circle cx={0} cy={HEAD_Y} r={R} fill={p.headTint ?? '#ffffff'} stroke={INK} strokeWidth={9} />
					<HairShape hair={p.hair ?? 'messy'} color={p.hairColor ?? '#4a2f20'} />
					<Face expr={p.expr ?? 'neutral'} frame={f} talk={p.talk} look={p.look ?? 0} seed={seed} glasses={p.glasses} />
					{p.mustache && <path d={`M 0 ${HEAD_Y + 40} Q -30 ${HEAD_Y + 26} -62 ${HEAD_Y + 46} Q -74 ${HEAD_Y + 50} -70 ${HEAD_Y + 36} Q -40 ${HEAD_Y + 60} 0 ${HEAD_Y + 50} Q 40 ${HEAD_Y + 60} 70 ${HEAD_Y + 36} Q 74 ${HEAD_Y + 50} 62 ${HEAD_Y + 46} Q 30 ${HEAD_Y + 26} 0 ${HEAD_Y + 40} Z`} fill="#6b6b6b" stroke={INK} strokeWidth={5} />}
				</g>
				{/* brazo delantero */}
				{armSvg(aR)}
				{p.handR && <g transform={`translate(${aR.hx} ${aR.hy})`}>{p.handR}</g>}
			</g>
		</g>
	);
};

export const Defs: React.FC = () => (
	<defs>
		<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" /></filter>
		<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
	</defs>
);
