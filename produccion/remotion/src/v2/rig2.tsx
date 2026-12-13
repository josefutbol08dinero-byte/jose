import React, {useId} from 'react';

// Personaje v2 de "Sabas esto": cuerpo de frijol grande con ropa de color, sombreado suave,
// brillo en el pelo, zapatos y luz de la escena (filtro). Origen = centro de los pies. Alto = 678 u.

export const INK = '#1f1510';
export type Expr = 'neutral' | 'determined' | 'laugh' | 'smug' | 'sad' | 'sick' | 'happy' | 'shock' | 'skeptic' | 'angry' | 'vomit' | 'furious' | 'embarrassed';
export type Hair = 'messy' | 'grey' | 'bald' | 'side' | 'bun' | 'none';
export type Arm = [number, number];
export type Outfit = 'labcoat' | 'suit' | 'dress' | 'tux';

export type CharProps = {
	x: number; y: number; s?: number; flip?: boolean; frame: number;
	outfit?: Outfit; base?: string; coat?: string; shirt?: string; tie?: string; shoes?: string;
	hair?: Hair; hairColor?: string; mustache?: boolean; glasses?: boolean; bowtie?: boolean; headMirror?: boolean; medal?: boolean; cap?: string; vest?: boolean; helmet?: string; tunic?: string; sleeve?: string; glove?: string; bandage?: boolean; soot?: number;
	headTint?: string; expr?: Expr; talk?: boolean; look?: number;
	armL?: Arm; armR?: Arm; walk?: number; run?: boolean;
	bob?: number; bobSpeed?: number; tilt?: number; headTilt?: number; squash?: number;
	handR?: React.ReactNode; handL?: React.ReactNode; seed?: number; light?: string; noLegs?: boolean;
};

export const SH_Y = -420, SH_X = 80, UP = 96, LOW = 92, HEAD_Y = -566, R = 116;
const rad = (d: number) => (d * Math.PI) / 180;

export function armPoints(side: 1 | -1, a: Arm) {
	const sx = SH_X * side, sy = SH_Y;
	const a1 = rad(a[0]);
	const ex = sx + Math.sin(a1) * UP * side, ey = sy + Math.cos(a1) * UP;
	const a2 = rad(a[0] + a[1]);
	const hx = ex + Math.sin(a2) * LOW * side, hy = ey + Math.cos(a2) * LOW;
	return {sx, sy, ex, ey, hx, hy};
}

const blink = (f: number, seed: number) => {
	const period = 88 + (seed % 5) * 19;
	const t = (f + seed * 13) % period;
	return t < 4 ? [0.3, 0.05, 0.05, 0.5][t] : 1;
};

const Face: React.FC<{expr: Expr; f: number; talk?: boolean; look: number; seed: number; glasses?: boolean}> = ({expr, f, talk, look, seed, glasses}) => {
	const open = blink(f, seed);
	const ex = 40, ey = HEAD_Y + 4, px = look * 8;
	const eye = (side: number) => {
		const cx = side * ex + px;
		if (expr === 'laugh' || expr === 'happy')
			return <path d={`M ${cx - 16} ${ey + 5} Q ${cx} ${ey - 15} ${cx + 16} ${ey + 5}`} stroke={INK} strokeWidth={8} fill="none" strokeLinecap="round" />;
		if (expr === 'shock' || expr === 'vomit')
			return <g><circle cx={side * ex} cy={ey} r={20} fill="#fff" stroke={INK} strokeWidth={5} /><circle cx={cx} cy={ey} r={7} fill={INK} /></g>;
		if (expr === 'embarrassed')
			return <line x1={cx - 13} y1={ey} x2={cx + 13} y2={ey} stroke={INK} strokeWidth={7} strokeLinecap="round" />;
		return <g><ellipse cx={cx} cy={ey} rx={11} ry={12 * open} fill={INK} />{open > 0.6 && <circle cx={cx + 3} cy={ey - 4} r={3} fill="#fff" />}</g>;
	};
	const ang: Record<Expr, number> = {neutral: 0, determined: 18, angry: 26, furious: 32, laugh: -10, smug: 10, sad: -22, sick: -18, happy: -8, shock: -14, skeptic: 0, vomit: -20, embarrassed: -16};
	const brow = (side: number) => {
		let a = ang[expr];
		let lift = expr === 'shock' || expr === 'vomit' ? -16 : 0;
		if (expr === 'skeptic') { a = side > 0 ? -16 : 14; lift = side > 0 ? -12 : 2; }
		if (expr === 'smug') a = side > 0 ? 4 : 16;
		const cx = side * 42, cy = HEAD_Y - 38 + lift;
		const dy = Math.tan(rad(a)) * 24;
		return <line x1={cx - side * 25} y1={cy + dy} x2={cx + side * 25} y2={cy - dy} stroke={INK} strokeWidth={11} strokeLinecap="round" />;
	};
	const my = HEAD_Y + 64;
	let mouth: React.ReactNode;
	if (talk) {
		const o = Math.max(0, Math.sin(f * 0.95 + seed) * 0.6 + Math.sin(f * 1.73) * 0.4);
		mouth = <g><ellipse cx={0} cy={my} rx={24} ry={4 + 17 * o} fill={INK} />{o > 0.4 && <ellipse cx={0} cy={my + 9 * o} rx={11} ry={5 * o} fill="#e25b6a" />}</g>;
	} else if (expr === 'laugh') {
		const o = 0.75 + 0.25 * Math.sin(f * 1.4);
		mouth = <g><path d={`M -40 ${my - 10} Q 0 ${my + 54 * o} 40 ${my - 10} Z`} fill={INK} /><ellipse cx={0} cy={my + 19 * o} rx={17} ry={9 * o} fill="#e25b6a" /></g>;
	} else if (expr === 'happy') {
		mouth = <g><path d={`M -34 ${my - 6} Q 0 ${my + 36} 34 ${my - 6} Z`} fill={INK} /><ellipse cx={0} cy={my + 12} rx={13} ry={6} fill="#e25b6a" /></g>;
	} else if (expr === 'sad' || expr === 'embarrassed') {
		mouth = <path d={`M -26 ${my + 10} Q 0 ${my - 14} 26 ${my + 10}`} stroke={INK} strokeWidth={8} fill="none" strokeLinecap="round" />;
	} else if (expr === 'sick') {
		mouth = <path d={`M -30 ${my} q 7.5 -9 15 0 t 15 0 t 15 0 t 15 0`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />;
	} else if (expr === 'shock') {
		mouth = <ellipse cx={0} cy={my + 4} rx={14} ry={19} fill={INK} />;
	} else if (expr === 'vomit') {
		mouth = <ellipse cx={0} cy={my + 6} rx={26} ry={22} fill={INK} />;
	} else if (expr === 'smug') {
		mouth = <path d={`M -22 ${my + 2} Q 8 ${my + 11} 32 ${my - 11}`} stroke={INK} strokeWidth={8} fill="none" strokeLinecap="round" />;
	} else if (expr === 'furious') {
		mouth = <g><rect x={-30} y={my - 10} width={60} height={24} rx={8} fill="#fff" stroke={INK} strokeWidth={6} /><line x1={-30} y1={my + 2} x2={30} y2={my + 2} stroke={INK} strokeWidth={4} /></g>;
	} else if (expr === 'determined' || expr === 'angry') {
		mouth = <line x1={-23} y1={my + 2} x2={23} y2={my + 2} stroke={INK} strokeWidth={8} strokeLinecap="round" />;
	} else {
		mouth = <line x1={-17} y1={my} x2={17} y2={my} stroke={INK} strokeWidth={7} strokeLinecap="round" />;
	}
	const blush = expr === 'embarrassed' ? 0.7 : expr === 'sick' || expr === 'vomit' ? 0 : 0.3;
	return (
		<g>
			<ellipse cx={-70} cy={HEAD_Y + 40} rx={21} ry={12} fill="#ff6f86" opacity={blush} />
			<ellipse cx={70} cy={HEAD_Y + 40} rx={21} ry={12} fill="#ff6f86" opacity={blush} />
			{expr === 'embarrassed' && [-1, 1].map((sd) => <g key={sd} stroke="#e0485f" strokeWidth={4} opacity={0.7}>{[0, 1, 2].map((k) => <line key={k} x1={sd * 58 + k * 10 - 10} y1={HEAD_Y + 30} x2={sd * 58 + k * 10 - 16} y2={HEAD_Y + 48} />)}</g>)}
			{eye(-1)}{eye(1)}{brow(-1)}{brow(1)}
			{(expr === 'sick' || expr === 'vomit') && <g opacity={0.55}><path d={`M -60 ${ey + 22} q 18 10 36 0`} stroke="#3c6b2a" strokeWidth={5} fill="none" /><path d={`M 24 ${ey + 22} q 18 10 36 0`} stroke="#3c6b2a" strokeWidth={5} fill="none" /></g>}
			{glasses && <g fill="none" stroke={INK} strokeWidth={6}><circle cx={-ex} cy={ey} r={29} fill="rgba(200,230,255,0.22)" /><circle cx={ex} cy={ey} r={29} fill="rgba(200,230,255,0.22)" /><line x1={-11} y1={ey} x2={11} y2={ey} /><path d={`M ${-ex - 18} ${ey - 14} l 10 -6`} stroke="#fff" strokeWidth={4} /><path d={`M ${ex - 18} ${ey - 14} l 10 -6`} stroke="#fff" strokeWidth={4} /></g>}
			{mouth}
		</g>
	);
};

const HairShape: React.FC<{hair: Hair; color: string}> = ({hair, color}) => {
	const y = HEAD_Y;
	const hl = 'rgba(255,255,255,0.28)';
	if (hair === 'messy')
		return <g><path d={`M -114 ${y - 22} Q -122 ${y - 122} -42 ${y - 128} L -56 ${y - 156} L -6 ${y - 131} L 14 ${y - 164} L 42 ${y - 127} L 92 ${y - 142} L 82 ${y - 104} Q 124 ${y - 80} 114 ${y - 22} Q 84 ${y - 92} 22 ${y - 86} L 34 ${y - 62} Q -30 ${y - 94} -80 ${y - 64} L -72 ${y - 90} Q -102 ${y - 68} -114 ${y - 22} Z`} fill={color} stroke={INK} strokeWidth={8} strokeLinejoin="round" />
			<path d={`M -70 ${y - 108} Q -30 ${y - 124} 10 ${y - 118}`} stroke={hl} strokeWidth={9} fill="none" strokeLinecap="round" /></g>;
	if (hair === 'side')
		return <g><path d={`M -116 ${y - 14} Q -122 ${y - 126} 0 ${y - 124} Q 120 ${y - 122} 116 ${y - 14} Q 98 ${y - 86} 10 ${y - 84} Q -40 ${y - 98} -74 ${y - 60} Q -100 ${y - 48} -116 ${y - 14} Z`} fill={color} stroke={INK} strokeWidth={8} />
			<path d={`M -40 ${y - 110} Q 20 ${y - 118} 70 ${y - 100}`} stroke={hl} strokeWidth={8} fill="none" strokeLinecap="round" /></g>;
	if (hair === 'bun')
		return <g><circle cx={0} cy={y - 140} r={46} fill={color} stroke={INK} strokeWidth={8} />
			<path d={`M -118 ${y + 30} Q -132 ${y - 128} 0 ${y - 124} Q 132 ${y - 128} 118 ${y + 30} Q 104 ${y - 70} 0 ${y - 82} Q -104 ${y - 70} -118 ${y + 30} Z`} fill={color} stroke={INK} strokeWidth={8} />
			<path d={`M -50 ${y - 108} Q 0 ${y - 118} 50 ${y - 108}`} stroke={hl} strokeWidth={8} fill="none" strokeLinecap="round" /></g>;
	if (hair === 'grey')
		return <g fill={color} stroke={INK} strokeWidth={7}><path d={`M -120 ${y + 14} Q -142 ${y - 44} -102 ${y - 74} Q -92 ${y - 30} -108 ${y + 16} Z`} /><path d={`M 120 ${y + 14} Q 142 ${y - 44} 102 ${y - 74} Q 92 ${y - 30} 108 ${y + 16} Z`} /></g>;
	return null;
};

export const Character: React.FC<CharProps> = (p) => {
	const uid = useId().replace(/[^a-zA-Z0-9]/g, '');
	const s = p.s ?? 1, seed = p.seed ?? 1, f = p.frame;
	const bobAmt = p.bob ?? 5;
	const bob = bobAmt * Math.sin(f * (p.bobSpeed ?? 0.13) + seed);
	const walk = p.walk ?? 0;
	const legAmp = p.run ? 34 : 22;
	const legSwing = walk ? Math.sin(walk) * legAmp : 0;
	const step = walk ? Math.abs(Math.sin(walk)) * (p.run ? 26 : 12) : 0;
	const sq = p.squash ?? 0;
	const aL = armPoints(-1, p.armL ?? [10, 6]);
	const aR = armPoints(1, p.armR ?? [10, 6]);
	const outfit = p.outfit ?? 'labcoat';
	const base = p.base ?? '#e8973a';
	const coat = p.coat ?? '#f7f7f3';
	const shirt = p.shirt ?? '#ffffff';
	const shoes = p.shoes ?? '#3a2a22';
	const body = 'M -88 -456 Q 0 -478 88 -456 Q 124 -340 100 -234 Q 0 -204 -100 -234 Q -124 -340 -88 -456 Z';
	const leg = (side: number, sw: number) => {
		const hx = side * 32, hy = -232;
		const lift = sw ? Math.max(0, -Math.cos(rad(sw * 3))) * 0 : 0;
		const fx = side * 40 + Math.sin(rad(sw)) * 130, fy = -(sw ? Math.abs(Math.sin(rad(sw))) * 22 : 0) - lift;
		return <g><line x1={hx} y1={hy} x2={fx} y2={fy} stroke={INK} strokeWidth={13} strokeLinecap="round" />
			<path d={`M ${fx - 22} ${fy + 2} Q ${fx - 22} ${fy - 20} ${fx + side * 8} ${fy - 18} Q ${fx + side * 34} ${fy - 16} ${fx + side * 34} ${fy + 2} Z`} fill={shoes} stroke={INK} strokeWidth={6} strokeLinejoin="round" /></g>;
	};
	const armSvg = (a: ReturnType<typeof armPoints>) => (
		<g>
			<polyline points={`${a.sx},${a.sy} ${a.ex},${a.ey} ${a.hx},${a.hy}`} stroke={INK} strokeWidth={p.sleeve ? 30 : 13} fill="none" strokeLinecap="round" strokeLinejoin="round" />
			{p.sleeve && <polyline points={`${a.sx},${a.sy} ${a.ex},${a.ey} ${a.hx},${a.hy}`} stroke={p.sleeve} strokeWidth={17} fill="none" strokeLinecap="round" strokeLinejoin="round" />}
			<circle cx={a.hx} cy={a.hy} r={p.glove ? 19 : 15} fill={p.glove ?? INK} stroke={INK} strokeWidth={p.glove ? 6 : 0} />
		</g>
	);
	const clip = `b${uid}`, hclip = `h${uid}`;
	return (
		<g transform={`translate(${p.x} ${p.y}) scale(${(p.flip ? -1 : 1) * s * (1 + sq * 0.12)} ${s * (1 - sq * 0.12)})`}>
			<defs>
				<clipPath id={clip}><path d={body} /></clipPath>
				<clipPath id={hclip}><circle cx={0} cy={HEAD_Y} r={R} /></clipPath>
				<linearGradient id={`sh${uid}`} x1="0" y1="0" x2="1" y2="0.3"><stop offset="0.45" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#2a1a40" stopOpacity="0.32" /></linearGradient>
				<radialGradient id={`hs${uid}`} cx="0.35" cy="0.3" r="0.8"><stop offset="0.55" stopColor="#000" stopOpacity="0" /><stop offset="1" stopColor="#3a2850" stopOpacity="0.22" /></radialGradient>
			</defs>
			<g filter={p.light ? `url(#${p.light})` : undefined}>
				<g transform={`translate(0 ${-Math.abs(bob) - step}) rotate(${p.tilt ?? 0} 0 -240)`}>
					{!p.noLegs && <>{leg(-1, legSwing)}{leg(1, -legSwing)}</>}
					{armSvg(aL)}
					{p.handL && <g transform={`translate(${aL.hx} ${aL.hy})`}>{p.handL}</g>}
					{/* cuerpo + ropa */}
					<path d={body} fill={outfit === 'labcoat' ? coat : base} stroke={INK} strokeWidth={9} strokeLinejoin="round" />
					<g clipPath={`url(#${clip})`}>
						{outfit === 'labcoat' && <>
							<path d="M -40 -470 L 40 -470 L 30 -200 L -30 -200 Z" fill={base} />
							<path d="M -40 -470 L -20 -380 L -46 -200" stroke={INK} strokeWidth={6} fill="none" strokeLinejoin="round" />
							<path d="M 40 -470 L 20 -380 L 46 -200" stroke={INK} strokeWidth={6} fill="none" strokeLinejoin="round" />
							<path d="M -40 -470 L -62 -420 L -20 -388" stroke={INK} strokeWidth={5} fill="#ecebe6" strokeLinejoin="round" />
							<path d="M 40 -470 L 62 -420 L 20 -388" stroke={INK} strokeWidth={5} fill="#ecebe6" strokeLinejoin="round" />
							<rect x={-86} y={-330} width={36} height={30} rx={4} fill="none" stroke={INK} strokeWidth={5} />
							<line x1={-76} y1={-346} x2={-76} y2={-326} stroke="#2a6fd6" strokeWidth={6} strokeLinecap="round" />
							<line x1={-64} y1={-342} x2={-64} y2={-326} stroke="#d62a2a" strokeWidth={6} strokeLinecap="round" />
							<path d="M -14 -470 L 0 -440 L 14 -470 Z" fill={shirt} stroke={INK} strokeWidth={4} />
						</>}
						{(outfit === 'suit' || outfit === 'tux') && <>
							<path d="M -38 -470 L 0 -380 L 38 -470 Z" fill={shirt} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
							<path d="M -38 -470 L -6 -372 L -30 -300" stroke={INK} strokeWidth={5} fill="none" />
							<path d="M 38 -470 L 6 -372 L 30 -300" stroke={INK} strokeWidth={5} fill="none" />
							{[-330, -280].map((yy) => <circle key={yy} cx={0} cy={yy} r={6} fill={INK} opacity={0.7} />)}
						</>}
						{outfit === 'dress' && <>
							<path d="M -100 -300 Q 0 -286 100 -300 L 100 -284 Q 0 -270 -100 -284 Z" fill="#3a2350" />
							<path d="M -30 -470 Q 0 -430 30 -470" stroke={INK} strokeWidth={5} fill="#fff" />
							{[0, 1, 2, 3, 4, 5].map((k) => <circle key={k} cx={-70 + (k % 3) * 70} cy={-250 + Math.floor(k / 3) * -110 - 40} r={9} fill="#fff" opacity={0.5} />)}
						</>}
						<rect x={-130} y={-480} width={260} height={300} fill={`url(#sh${uid})`} />
					</g>
					<path d={body} fill="none" stroke={INK} strokeWidth={9} strokeLinejoin="round" />
					{p.tie && <path d="M -9 -440 L 9 -440 L 14 -350 L 0 -330 L -14 -350 Z" fill={p.tie} stroke={INK} strokeWidth={5} />}
					{(p.bowtie || outfit === 'tux') && <path d="M -32 -456 L -4 -444 L -4 -432 L -32 -420 Z M 32 -456 L 4 -444 L 4 -432 L 32 -420 Z" fill={outfit === 'tux' ? '#111' : '#c0392b'} stroke={INK} strokeWidth={4} />}
					{p.vest && <g opacity={0.95}>
						<path d="M -96 -440 L -60 -446 L -40 -300 L -40 -170 L -112 -170 Q -122 -300 -96 -440 Z" fill="#cdf23a" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
						<path d="M 96 -440 L 60 -446 L 40 -300 L 40 -170 L 112 -170 Q 122 -300 96 -440 Z" fill="#cdf23a" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
						<rect x={-114} y={-262} width={74} height={18} fill="#e9eef0" stroke="#8a9aa0" strokeWidth={3} />
						<rect x={40} y={-262} width={74} height={18} fill="#e9eef0" stroke="#8a9aa0" strokeWidth={3} />
						<rect x={-112} y={-214} width={72} height={18} fill="#e9eef0" stroke="#8a9aa0" strokeWidth={3} />
						<rect x={40} y={-214} width={72} height={18} fill="#e9eef0" stroke="#8a9aa0" strokeWidth={3} />
					</g>}
					{p.tunic && <g>
						<path d={body} fill={p.tunic} stroke={INK} strokeWidth={9} strokeLinejoin="round" />
						<path d="M -40 -472 Q 0 -440 40 -472 L 36 -446 Q 0 -420 -36 -446 Z" fill={p.tunic} stroke={INK} strokeWidth={5} />
						<line x1={0} y1={-440} x2={0} y2={-214} stroke={INK} strokeWidth={4} opacity={0.6} />
						{[-410, -370, -330, -290].map((yy) => <circle key={yy} cx={0} cy={yy} r={8} fill="#d9dde2" stroke={INK} strokeWidth={3} />)}
						<rect x={-108} y={-262} width={216} height={22} fill="#141414" stroke={INK} strokeWidth={4} />
						<rect x={-14} y={-266} width={28} height={30} rx={4} fill="#c9ccd1" stroke={INK} strokeWidth={4} />
						<text x={-64} y={-432} fontSize={26} fontFamily="Montserrat" fontWeight={900} fill="#d9dde2">A</text>
						<text x={40} y={-432} fontSize={26} fontFamily="Montserrat" fontWeight={900} fill="#d9dde2">7</text>
					</g>}
					{p.medal && <g><path d="M -28 -464 L 0 -380 L 28 -464" stroke="#c0392b" strokeWidth={15} fill="none" /><circle cx={0} cy={-362} r={34} fill="#f6c343" stroke="#9a6c0a" strokeWidth={6} /><circle cx={0} cy={-362} r={20} fill="none" stroke="#9a6c0a" strokeWidth={3} /><path d="M -14 -376 Q 0 -386 12 -374" stroke="#fff6c8" strokeWidth={5} fill="none" strokeLinecap="round" /></g>}
					{/* cabeza */}
					<g transform={`rotate(${p.headTilt ?? 0} 0 -460)`}>
						<circle cx={0} cy={HEAD_Y} r={R} fill={p.headTint ?? '#ffffff'} />
						<circle cx={0} cy={HEAD_Y} r={R} fill={`url(#hs${uid})`} />
						<circle cx={0} cy={HEAD_Y} r={R} fill="none" stroke={INK} strokeWidth={9} />
						<HairShape hair={p.hair ?? 'messy'} color={p.hairColor ?? '#5a3825'} />
						{p.cap && <g>
							<path d={`M -124 ${HEAD_Y - 52} Q -128 ${HEAD_Y - 150} 0 ${HEAD_Y - 158} Q 128 ${HEAD_Y - 150} 124 ${HEAD_Y - 52} Z`} fill={p.cap} stroke={INK} strokeWidth={8} strokeLinejoin="round" />
							<path d={`M -132 ${HEAD_Y - 58} Q 0 ${HEAD_Y - 34} 132 ${HEAD_Y - 58} L 128 ${HEAD_Y - 78} Q 0 ${HEAD_Y - 58} -128 ${HEAD_Y - 78} Z`} fill="#1a1a1a" stroke={INK} strokeWidth={6} />
							<path d={`M -126 ${HEAD_Y - 50} Q 0 ${HEAD_Y - 2} 126 ${HEAD_Y - 50} Q 60 ${HEAD_Y - 40} 0 ${HEAD_Y - 38} Q -60 ${HEAD_Y - 40} -126 ${HEAD_Y - 50} Z`} fill="#111" stroke={INK} strokeWidth={6} />
							<circle cx={0} cy={HEAD_Y - 108} r={20} fill="#f6c343" stroke="#9a6c0a" strokeWidth={5} />
							<path d={`M -70 ${HEAD_Y - 138} Q -10 ${HEAD_Y - 152} 50 ${HEAD_Y - 142}`} stroke="rgba(255,255,255,0.3)" strokeWidth={8} fill="none" strokeLinecap="round" />
						</g>}
						{p.helmet && <g>
							<path d={`M -112 ${HEAD_Y - 40} Q -122 ${HEAD_Y - 150} -60 ${HEAD_Y - 210} Q 0 ${HEAD_Y - 262} 60 ${HEAD_Y - 210} Q 122 ${HEAD_Y - 150} 112 ${HEAD_Y - 40} Z`} fill={p.helmet} stroke={INK} strokeWidth={8} strokeLinejoin="round" />
							<path d={`M -132 ${HEAD_Y - 36} Q 0 ${HEAD_Y - 14} 132 ${HEAD_Y - 36} L 126 ${HEAD_Y - 58} Q 0 ${HEAD_Y - 40} -126 ${HEAD_Y - 58} Z`} fill={p.helmet} stroke={INK} strokeWidth={6} />
							<circle cx={0} cy={HEAD_Y - 262} r={16} fill={p.helmet} stroke={INK} strokeWidth={6} />
							<path d={`M 0 ${HEAD_Y - 156} l 12 26 l 28 2 l -22 18 l 8 28 l -26 -16 l -26 16 l 8 -28 l -22 -18 l 28 -2 Z`} fill="#dfe3e8" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
							<path d={`M -70 ${HEAD_Y - 170} Q -50 ${HEAD_Y - 220} -10 ${HEAD_Y - 238}`} stroke="rgba(255,255,255,0.28)" strokeWidth={9} fill="none" strokeLinecap="round" />
							<path d={`M -96 ${HEAD_Y - 40} Q -60 ${HEAD_Y + 70} 0 ${HEAD_Y + 96} Q 60 ${HEAD_Y + 70} 96 ${HEAD_Y - 40}`} stroke="#222" strokeWidth={5} fill="none" opacity={0.55} />
						</g>}
						{p.soot ? <circle cx={0} cy={HEAD_Y} r={R - 4} fill="#2a2420" opacity={p.soot * 0.55} /> : null}
						{p.bandage && <g>
							<path d={`M -116 ${HEAD_Y - 50} Q 0 ${HEAD_Y - 100} 116 ${HEAD_Y - 50} L 114 ${HEAD_Y - 14} Q 0 ${HEAD_Y - 64} -114 ${HEAD_Y - 14} Z`} fill="#f4f1ea" stroke={INK} strokeWidth={6} />
							<path d={`M 40 ${HEAD_Y - 76} l 22 -4 M 50 ${HEAD_Y - 88} l 0 22`} stroke="#c0392b" strokeWidth={8} strokeLinecap="round" />
						</g>}
						{p.headMirror && <g><line x1={-90} y1={HEAD_Y - 70} x2={90} y2={HEAD_Y - 70} stroke={INK} strokeWidth={8} /><circle cx={0} cy={HEAD_Y - 92} r={34} fill="#dfe7ee" stroke={INK} strokeWidth={6} /><circle cx={0} cy={HEAD_Y - 92} r={9} fill={INK} /><path d={`M -18 ${HEAD_Y - 104} q 8 -8 18 -6`} stroke="#fff" strokeWidth={5} fill="none" /></g>}
						<Face expr={p.expr ?? 'neutral'} f={f} talk={p.talk} look={p.look ?? 0} seed={seed} glasses={p.glasses} />
						{p.mustache && <path d={`M 0 ${HEAD_Y + 42} Q -30 ${HEAD_Y + 28} -64 ${HEAD_Y + 48} Q -78 ${HEAD_Y + 52} -72 ${HEAD_Y + 36} Q -42 ${HEAD_Y + 62} 0 ${HEAD_Y + 52} Q 42 ${HEAD_Y + 62} 72 ${HEAD_Y + 36} Q 78 ${HEAD_Y + 52} 64 ${HEAD_Y + 48} Q 30 ${HEAD_Y + 28} 0 ${HEAD_Y + 42} Z`} fill="#7a7a7a" stroke={INK} strokeWidth={5} />}
					</g>
					{armSvg(aR)}
					{p.handR && <g transform={`translate(${aR.hx} ${aR.hy})`}>{p.handR}</g>}
				</g>
			</g>
		</g>
	);
};

/** Filtros de luz por escenario: multiplican el color del personaje por la luz del set */
export const LightDefs: React.FC = () => (
	<defs>
		<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" /></filter>
		<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter>
		{[
			['lit-lab', 1.0, 0.93, 0.80], ['lit-morning', 1.0, 0.9, 0.86], ['lit-aula', 0.97, 0.92, 0.84],
			['lit-stage', 1.02, 0.95, 0.82], ['lit-sad', 0.82, 0.88, 1.0], ['lit-sick', 0.9, 1.0, 0.82],
		].map(([id, r, g, b]) => (
			<filter id={id as string} key={id as string} colorInterpolationFilters="sRGB">
				<feColorMatrix type="matrix" values={`${r} 0 0 0 0  0 ${g} 0 0 0  0 0 ${b} 0 0  0 0 0 1 0`} />
			</filter>
		))}
	</defs>
);
