import React from 'react';
import {AbsoluteFill, Easing, interpolate} from 'remotion';
import {Character, INK, Arm} from './rig';
import {Bg, Vignette, Stage, SvgLayer, Glass, Paper, Bacterium, Confetti, Sparkle, Tag, wf, ease, pop, poseAt, valAt, lerp, clamp, useLocal, W, H, FPS} from './lib';
import {Stomach} from './Stomach';

// Paleta de personajes
const DOC = {coat: '#f6f6f2', shirt: '#8ec5f0', hair: 'messy' as const, hairColor: '#5a3825', tie: '#2f6fb0', seed: 1};
const OLD1 = {coat: '#f0efe8', shirt: '#d9d4c3', hair: 'grey' as const, hairColor: '#d8d8d8', mustache: true, tie: '#7b2d26', seed: 3};
const OLD2 = {coat: '#ecebe4', shirt: '#c9dcc8', hair: 'bald' as const, glasses: true, tie: '#3c5a3a', seed: 5};
const OLD3 = {coat: '#efeee6', shirt: '#e3cfc6', hair: 'side' as const, hairColor: '#9a9a9a', glasses: true, tie: '#2d3b6b', seed: 7};
const CROSS: Arm = [-22, -112];
const FLOOR = 1790;

const Table: React.FC<{x: number; y: number; w?: number}> = ({x, y, w = 260}) => (
	<g>
		<ellipse cx={x} cy={FLOOR + 6} rx={w * 0.6} ry={18} fill="#000" opacity={0.3} filter="url(#soft)" />
		<rect x={x - w / 2 + 20} y={y} width={16} height={FLOOR - y} fill="#5b3a26" stroke={INK} strokeWidth={6} />
		<rect x={x + w / 2 - 36} y={y} width={16} height={FLOOR - y} fill="#5b3a26" stroke={INK} strokeWidth={6} />
		<rect x={x - w / 2} y={y - 22} width={w} height={30} rx={6} fill="#8a5a3b" stroke={INK} strokeWidth={7} />
	</g>
);

const TestTube: React.FC<{f: number; tilt?: number; fill?: number}> = ({f, tilt = 0, fill = 0.7}) => (
	<g transform={`rotate(${tilt})`}>
		<ellipse cx={0} cy={10} rx={30} ry={46} fill="#7dff4f" opacity={0.22 * fill + 0.05 * Math.sin(f * 0.4)} filter="url(#glow)" />
		<clipPath id="tt"><rect x={-14} y={-60} width={28} height={110} rx={14} /></clipPath>
		<rect x={-30} y={50 - 110 * fill} width={60} height={120} fill="#5ee03a" clipPath="url(#tt)" />
		<rect x={-14} y={-60} width={28} height={110} rx={14} fill="rgba(220,240,255,0.2)" stroke={INK} strokeWidth={5} />
		<rect x={-18} y={-70} width={36} height={14} rx={4} fill="#b44" stroke={INK} strokeWidth={4} />
	</g>
);

// ---------------- Escena 1: el gancho ----------------
export const S1: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const armR = poseAt(f, [[0, [18, 10]], [10, [168, -18]], [dur, [172, -22]]]);
	const z = ease(f, 0, dur, 1, 1.16, Easing.inOut(Easing.sin));
	return (
		<AbsoluteFill>
			<Bg src="lab.jpg" dur={dur} zoom={[1.04, 1.12]} />
			<Stage zoom={z} cx={560} cy={1000}>
				<SvgLayer>
					<Character x={540} y={FLOOR} s={1.38} frame={f} {...DOC} expr={f < 10 ? 'neutral' : 'determined'} armR={armR} armL={[16, 8]} look={0.3}
						handR={<Glass f={f} fill={0.8} />} />
					<Sparkle x={640} y={760} f={f} at={wf(1, 6)} s={1.32} />
					<Sparkle x={470} y={700} f={f} at={wf(1, 6) + 5} s={0.7} />
				</SvgLayer>
			</Stage>
			<Vignette />
		</AbsoluteFill>
	);
};

// ---------------- Escena 2: los médicos de los 80 ----------------
export const S2: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const px = ease(f, 0, dur, 40, -40, Easing.inOut(Easing.sin));
	const nod = (seed: number) => (f > wf(2, 7) && f < wf(2, 10) ? Math.sin((f + seed) * 0.6) * 5 : 0);
	return (
		<AbsoluteFill>
			<Bg src="aula.jpg" dur={dur} zoom={[1.08, 1.12]} pan={[50, -50]} />
			<Stage>
				<SvgLayer>
					<g transform={`translate(${px} 0)`}>
						<Character x={250} y={FLOOR} s={1.1} frame={f} {...OLD2} expr="smug" armL={CROSS} armR={CROSS} headTilt={nod(0)} flip />
						<Character x={810} y={FLOOR} s={1.1} frame={f} {...OLD3} expr="smug" armL={CROSS} armR={CROSS} headTilt={nod(9)} />
						<Character x={530} y={FLOOR + 30} s={1.22} frame={f} {...OLD1} expr={f > wf(2, 15) ? 'determined' : 'smug'} armL={CROSS}
							armR={poseAt(f, [[0, CROSS], [wf(2, 14), CROSS], [wf(2, 15), [150, 40]], [dur, [150, 40]]])} headTilt={nod(4)} />
					</g>
					<Tag text="AÑOS 80" x={540} y={330} f={f} at={wf(2, 3)} bg="#ff7eb6" rot={-6} />
					<Tag text="ÚLCERA = ESTRÉS" x={540} y={520} f={f} at={wf(2, 15)} bg="#ffd23f" rot={3} size={70} />
				</SvgLayer>
			</Stage>
			<Vignette />
		</AbsoluteFill>
	);
};

// ---------------- Escena 3: se rieron en su cara ----------------
export const S3: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const laughAt = wf(3, 12);
	const laughing = f >= laughAt;
	const shake = laughing ? 5 : 0;
	const lt = (seed: number) => (laughing ? Math.sin((f + seed) * 0.9) * 6 : 0);
	const point: Arm = [100, -8];
	return (
		<AbsoluteFill>
			<Bg src="aula.jpg" dur={dur} zoom={[1.12, 1.18]} pan={[-30, 10]} />
			<Stage shake={shake}>
				<SvgLayer>
					<Character x={250} y={FLOOR} s={1.2} frame={f} {...DOC} expr={laughing ? 'sad' : 'happy'} look={0.6}
						armR={poseAt(f, [[0, [20, 10]], [8, [140, -30]], [dur, [140, -30]]])} armL={[14, 8]}
						handR={<g transform="translate(10 -60)"><Paper doodle={pop(f, wf(3, 11))} w={0.9} /></g>} />
					<Character x={650} y={FLOOR} s={1.14} frame={f} {...OLD1} flip expr={laughing ? 'laugh' : 'skeptic'} tilt={lt(0)} armR={laughing ? point : CROSS} armL={laughing ? [-20, -80] : CROSS} />
					<Character x={900} y={FLOOR + 20} s={1.1} frame={f} {...OLD2} flip expr={laughing ? 'laugh' : 'skeptic'} tilt={lt(5)} armL={laughing ? [30, -120] : CROSS} armR={laughing ? [-10, -90] : CROSS} />
					{laughing && [0, 1, 2, 3].map((i) => {
						const t = f - laughAt - i * 5;
						if (t < 0) return null;
						return <text key={i} x={600 + i * 110 + Math.sin(t * 0.3 + i) * 20} y={760 - t * 6} fontFamily="Montserrat" fontWeight={900} fontSize={96 + (i % 2) * 26} fill="#fff" stroke={INK} strokeWidth={8} paintOrder="stroke" opacity={interpolate(t, [0, 4, 40, 55], [0, 1, 1, 0], clamp)} transform={`rotate(${-8 + i * 6} ${600 + i * 110} ${760 - t * 6})`}>JA</text>;
					})}
				</SvgLayer>
			</Stage>
			<Vignette />
		</AbsoluteFill>
	);
};

// ---------------- Escena 4: "¿Un bicho? ¿En el ácido?" ----------------
export const S4: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const nadaAt = wf(4, 10);
	const z = f < nadaAt ? ease(f, 0, nadaAt, 1, 1.06) : 1.06 + 0.16 * ease(f, nadaAt, nadaAt + 5, 0, 1, Easing.out(Easing.back(2)));
	return (
		<AbsoluteFill>
			<Bg src="aula.jpg" dur={dur} zoom={[1.35, 1.4]} pan={[60, 40]} blur={7} brightness={0.9} />
			<Stage zoom={z} cx={540} cy={900} punch>
				<SvgLayer>
					<Character x={540} y={2200} s={2.3} frame={f} {...OLD1} expr={f >= nadaAt ? 'smug' : 'skeptic'} talk={f < dur - 6} bob={2}
						armR={poseAt(f, [[0, [20, 10]], [wf(4, 2), [20, 10]], [wf(4, 4), [70, 80]], [dur, [80, 70]]])} armL={[16, 8]} />
					<Tag text="?" x={250} y={420} f={f} at={wf(4, 1)} bg="#fff" rot={-12} size={110} />
					<Tag text="?" x={840} y={380} f={f} at={wf(4, 6)} bg="#fff" rot={10} size={110} />
				</SvgLayer>
			</Stage>
			<Vignette strength={0.6} />
		</AbsoluteFill>
	);
};

// ---------------- Escena 5: rechazado x3 ----------------
export const S5: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const drops = [
		{at: wf(5, 1), x: 230, y: 760, r: -14},
		{at: wf(5, 5), x: 850, y: 700, r: 12},
		{at: wf(5, 8), x: 540, y: 660, r: -4},
	];
	const cloudAt = wf(5, 9);
	return (
		<AbsoluteFill>
			<Bg src="lab.jpg" dur={dur} zoom={[1.1, 1.14]} tint="#9fb2e0" brightness={0.85} />
			<Stage>
				<SvgLayer>
					<Character x={540} y={FLOOR} s={1.32} frame={f} {...DOC} expr="sad" headTilt={8} tilt={3} armL={[6, 4]} armR={[6, 4]} bob={2} bobSpeed={0.06} />
					{drops.map((d, i) => {
						const t = ease(f, d.at - 8, d.at, 0, 1, Easing.in(Easing.quad));
						if (f < d.at - 8) return null;
						const st = pop(f, d.at + 4, FPS, 14);
						return (
							<g key={i} transform={`translate(${d.x} ${lerp(-200, d.y, t)}) rotate(${d.r + (1 - t) * 40}) scale(1.5)`}>
								<Paper stamp={Math.min(1, st)} />
							</g>
						);
					})}
					{f >= cloudAt && (
						<g transform={`translate(540 ${lerp(60, 300, ease(f, cloudAt, cloudAt + 10))})`}>
							{Array.from({length: 12}).map((_, i) => {
								const yy = ((f - cloudAt) * 14 + i * 37) % 280;
								return <line key={i} x1={-110 + (i * 20)} y1={60 + yy} x2={-116 + i * 20} y2={86 + yy} stroke="#7fb2ff" strokeWidth={6} strokeLinecap="round" />;
							})}
							<path d="M -150 40 Q -170 -20 -100 -30 Q -80 -90 -10 -70 Q 40 -110 90 -60 Q 160 -60 150 0 Q 180 40 130 60 L -120 60 Q -170 60 -150 40 Z" fill="#8a93a3" stroke={INK} strokeWidth={8} />
						</g>
					)}
				</SvgLayer>
			</Stage>
			<Vignette strength={0.65} />
		</AbsoluteFill>
	);
};

// ---------------- Escena 6: se lo bebió ----------------
export const S6: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const shh = [wf(6, 4), wf(6, 13)];
	const pourA = wf(6, 20), pourB = wf(6, 24) + 4;
	const drink = wf(6, 25);
	const walkEnd = 30;
	const x = ease(f, 0, walkEnd, -200, 380, Easing.out(Easing.quad));
	const walking = f < walkEnd;
	const SHH: Arm = [150, 109];
	const POUR: Arm = [100, -10];
	const DRINK: Arm = [150, 104];
	const armR = poseAt(f, [
		[0, [20, 10]], [shh[0] - 4, [20, 10]], [shh[0] + 4, SHH], [shh[1] - 4, SHH], [shh[1] + 2, [60, 30]],
		[pourA - 6, [92, -6]], [pourA, POUR], [pourB, POUR], [drink - 2, [80, 10]], [drink + 6, DRINK], [dur, DRINK],
	]);
	const hasTube = f >= wf(6, 13) && f < drink - 2;
	const tubeTilt = valAt(f, [[pourA - 4, 0], [pourA + 2, 125], [pourB - 2, 130], [pourB + 4, 0]]);
	const fillTable = ease(f, pourA, pourB, 0, 0.8);
	const drinking = f >= drink - 2;
	const fillDrink = ease(f, drink + 6, dur - 6, 0.8, 0);
	const look = f > shh[0] && f < shh[1] ? Math.sign(Math.sin((f - shh[0]) * 0.18)) : 0.2;
	const wifeAt = wf(6, 11);
	return (
		<AbsoluteFill>
			<Bg src="lab.jpg" dur={dur} zoom={[1.05, 1.15]} pan={[30, -30]} />
			<Stage zoom={drinking ? ease(f, drink, drink + 10, 1, 1.18) : 1} cx={500} cy={1000}>
				<SvgLayer>
					<Table x={770} y={FLOOR - 260} />
					{!drinking && <g transform={`translate(770 ${FLOOR - 282})`}><Glass f={f} fill={fillTable} glow={fillTable > 0.05} s={1.32} /></g>}
					{/* chorro verde */}
					{f > pourA + 2 && f < pourB - 1 && <path d={`M ${x + 1.32 * 262} ${FLOOR - 1.32 * 440} Q ${x + 1.32 * 290} ${FLOOR - 470} 770 ${FLOOR - 400}`} stroke="#6cf04a" strokeWidth={10} fill="none" strokeLinecap="round" filter="url(#glow)" />}
					<Character x={x} y={FLOOR} s={1.32} frame={f} {...DOC} walk={walking ? f * 0.45 : 0} look={look}
						expr={drinking ? (f > dur - 10 ? 'shock' : 'determined') : f > shh[0] && f < shh[1] ? 'smug' : 'determined'}
						armR={armR} armL={walking ? [Math.sin(f * 0.45) * 25, 10] : [14, 8]} headTilt={drinking ? ease(f, drink, drink + 8, 0, -8) : 0}
						handR={hasTube ? <TestTube f={f} tilt={tubeTilt} /> : drinking ? <g transform="rotate(-105)"><Glass f={f} fill={fillDrink} /></g> : null} />
					{/* burbuja de pensamiento: ni su esposa */}
					{f >= wifeAt && f < wf(6, 13) + 4 && (
						<g transform={`translate(${x + 330} 600) scale(${pop(f, wifeAt)})`}>
							<circle cx={-170} cy={250} r={14} fill="#fff" stroke={INK} strokeWidth={5} />
							<circle cx={-130} cy={200} r={22} fill="#fff" stroke={INK} strokeWidth={5} />
							<ellipse cx={0} cy={0} rx={190} ry={170} fill="#fff" stroke={INK} strokeWidth={7} />
							<g transform="translate(0 130) scale(0.36)"><Character x={0} y={0} frame={f} coat="#ff8fab" shirt="#ffe" hair="side" hairColor="#7a3b1d" expr="happy" seed={9} shadow={0} /></g>
							<path d="M -110 -110 L 110 110 M 110 -110 L -110 110" stroke="#e63946" strokeWidth={18} strokeLinecap="round" opacity={ease(f, wifeAt + 6, wifeAt + 10)} />
						</g>
					)}
					<Tag text="¡GLUP!" x={760} y={620} f={f} at={wf(6, 28) + 3} bg="#7dff4f" rot={8} size={84} />
				</SvgLayer>
			</Stage>
			<Vignette />
		</AbsoluteFill>
	);
};

// ---------------- Escena 7: nada... y luego enfermo ----------------
export const S7: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const sickAt = wf(7, 3);
	const sick = f >= sickAt;
	const SHRUG: Arm = [70, 80];
	const BELLY: Arm = [-15, -75];
	return (
		<AbsoluteFill>
			<Bg src="lab.jpg" dur={dur} zoom={[1.1, 1.16]} tint={sick ? '#cfe8c0' : undefined} />
			<Stage shake={sick ? 1.5 : 0}>
				<SvgLayer>
					<Table x={830} y={FLOOR - 230} w={240} />
					<g transform={`translate(830 ${FLOOR - 264})`}>
						<ellipse cx={0} cy={0} rx={90} ry={22} fill="#fff" stroke={INK} strokeWidth={6} />
						<path d="M -50 -6 Q -40 -40 0 -34 Q 40 -40 50 -6 Z" fill="#e9a84c" stroke={INK} strokeWidth={5} />
						<path d="M -46 -14 L 46 -14" stroke="#5aa13a" strokeWidth={7} />
					</g>
					<Character x={400} y={FLOOR} s={1.32} frame={f} {...DOC} expr={sick ? 'sick' : 'skeptic'} headTint={sick ? '#d4efc2' : undefined}
						tilt={sick ? 6 + Math.sin(f * 0.15) * 2 : 0} headTilt={sick ? 6 : 0} look={sick ? 0.8 : 0}
						armL={poseAt(f, [[0, [14, 8]], [5, SHRUG], [sickAt - 3, SHRUG], [sickAt + 4, BELLY], [dur, BELLY]])}
						armR={poseAt(f, [[0, [14, 8]], [5, SHRUG], [sickAt - 3, SHRUG], [sickAt + 4, BELLY], [dur, BELLY]])} bob={sick ? 1 : 4} />
					{!sick && <Tag text="DÍA 1" x={540} y={360} f={f} at={2} bg="#fff" rot={-5} />}
					{sick && <Tag text="DÍA 5" x={540} y={360} f={f} at={sickAt} bg="#b5e48c" rot={5} />}
					{sick && [0, 1].map((i) => {
						const t = (f - sickAt + i * 12) % 26;
						return <path key={i} d="M 0 0 Q -10 18 0 26 Q 10 18 0 0 Z" fill="#8fd3ff" stroke={INK} strokeWidth={3} transform={`translate(${520 + i * 70} ${960 + t * 4}) scale(1.6)`} opacity={interpolate(t, [0, 4, 20, 26], [0, 1, 1, 0])} />;
					})}
				</SvgLayer>
			</Stage>
			<Vignette strength={sick ? 0.7 : 0.55} />
		</AbsoluteFill>
	);
};

// ---------------- Escena 8: endoscopio, día 10 ----------------
const EndoOverlay: React.FC<{f: number; label: string}> = ({f, label}) => (
	<AbsoluteFill style={{pointerEvents: 'none'}}>
		<AbsoluteFill style={{background: 'radial-gradient(circle at 50% 46%, rgba(0,0,0,0) 0, rgba(0,0,0,0) 470px, rgba(0,0,0,0.85) 540px, #000 600px)'}} />
		<div style={{position: 'absolute', top: 150, left: 90, fontFamily: 'Montserrat', fontWeight: 800, fontSize: 44, color: '#fff', display: 'flex', alignItems: 'center', gap: 16, letterSpacing: 2}}>
			<span style={{width: 30, height: 30, borderRadius: 15, background: '#ff2b2b', opacity: Math.floor(f / 12) % 2 ? 1 : 0.25, boxShadow: '0 0 20px #ff2b2b'}} />REC
		</div>
		<div style={{position: 'absolute', top: 150, right: 90, fontFamily: 'Montserrat', fontWeight: 800, fontSize: 40, color: '#fff', opacity: 0.85}}>{label}</div>
		<div style={{position: 'absolute', bottom: 260, left: 0, width: W, textAlign: 'center', fontFamily: 'monospace', fontSize: 34, color: '#9effa0', opacity: 0.8}}>ENDOSCOPIA · 1984 · 00:{String(10 + Math.floor(f / FPS)).padStart(2, '0')}:{String(f % FPS).padStart(2, '0')}</div>
	</AbsoluteFill>
);

export const S8: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const inflame = ease(f, wf(8, 8), wf(8, 8) + 15, 0, 1);
	const reveal = ease(f, wf(8, 9), wf(8, 13), 0.08, 1);
	return (
		<AbsoluteFill style={{background: '#000'}}>
			<Stomach dur={dur} speed={0.22} start={0.05} reveal={reveal} inflame={inflame} />
			<AbsoluteFill style={{background: `rgba(255,30,40,${0.12 * inflame * (0.6 + 0.4 * Math.sin(f * 0.3))})`, mixBlendMode: 'screen'}} />
			<EndoOverlay f={f} label="DÍA 10" />
		</AbsoluteFill>
	);
};

// ---------------- Escena 9: tenía razón ----------------
export const S9: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const z = 1 + 0.2 * ease(f, 0, 6, 0, 1, Easing.out(Easing.back(1.6)));
	return (
		<AbsoluteFill>
			<Bg src="lab.jpg" dur={dur} zoom={[1.15, 1.2]} />
			<AbsoluteFill style={{background: `repeating-conic-gradient(from ${f * 2}deg at 50% 45%, rgba(255,220,80,0.35) 0deg 10deg, rgba(255,220,80,0) 10deg 20deg)`, mixBlendMode: 'screen'}} />
			<Stage zoom={z} cx={540} cy={900} punch={false}>
				<SvgLayer>
					<Character x={540} y={FLOOR} s={1.38} frame={f} {...DOC} expr="smug" armL={CROSS} armR={CROSS} headTilt={-4} />
					<Sparkle x={330} y={600} f={f} at={2} />
					<Sparkle x={760} y={560} f={f} at={5} s={0.8} />
					<Sparkle x={800} y={820} f={f} at={9} s={0.6} />
				</SvgLayer>
			</Stage>
			<Vignette />
		</AbsoluteFill>
	);
};

// ---------------- Escena 10: Helicobacter pylori con traje espacial ----------------
export const S10: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const enter = ease(f, 0, 14, 1, 0, Easing.out(Easing.back(1.4)));
	const helmet = ease(f, wf(10, 12) - 2, wf(10, 12) + 8, 0, 1, Easing.out(Easing.back(1.8)));
	const acidStart = wf(10, 14);
	const bx = 540 + enter * 700, by = 980 + Math.sin(f * 0.08) * 20;
	return (
		<AbsoluteFill style={{background: '#000'}}>
			<Stomach dur={dur} speed={0.05} start={0.4} reveal={0.15} sway={0.25} fov={70} />
			<AbsoluteFill style={{backdropFilter: 'blur(3px)', background: 'rgba(40,0,0,0.25)'}} />
			<SvgLayer>
				<g transform={`translate(${bx} ${by})`}>
					<ellipse cx={0} cy={0} rx={300} ry={260} fill="#7dff4f" opacity={0.12} filter="url(#glow)" />
					<Bacterium f={f} s={2.5} mood={f > acidStart + 20 ? 'smug' : 'happy'} helmet={helmet} />
				</g>
				{f >= acidStart && Array.from({length: 9}).map((_, i) => {
					const t0 = acidStart + i * 6;
					const t = f - t0;
					if (t < 0) return null;
					const x0 = bx - 320 + i * 80;
					const hitY = by - Math.sqrt(Math.max(0, 375 * 375 - (x0 - bx) ** 2));
					const fallT = 14;
					let y = -80 + t * ((hitY + 80) / fallT);
					let x = x0;
					let o = 1;
					if (t > fallT) {
						const k = t - fallT;
						const dir = x0 < bx ? -1 : 1;
						x = x0 + dir * k * 12;
						y = hitY - k * 10 + k * k * 1.1;
						o = interpolate(k, [0, 18], [1, 0], clamp);
					}
					return (
						<g key={i} opacity={o}>
							<path d="M 0 -26 Q 16 0 0 14 Q -16 0 0 -26 Z" transform={`translate(${x} ${y}) scale(1.6)`} fill="#d7f032" stroke={INK} strokeWidth={3} />
							{t > fallT && t < fallT + 10 && <text x={x0} y={hitY - 40 - (t - fallT) * 3} fontFamily="Montserrat" fontWeight={900} fontSize={60} fill="#fff" stroke={INK} strokeWidth={8} paintOrder="stroke" textAnchor="middle">tss</text>}
						</g>
					);
				})}
				<Tag text="Helicobacter pylori" x={540} y={420} f={f} at={wf(10, 5)} bg="#7dff4f" rot={-3} size={62} />
				<Tag text="ANTIÁCIDO" x={300} y={1730} f={f} at={wf(10, 13) + 2} bg="#4cc9f0" rot={-6} size={52} />
			</SvgLayer>
			<Vignette strength={0.7} />
		</AbsoluteFill>
	);
};

// ---------------- Escena 11: se curó, y millones también ----------------
export const S11: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const pillAt = wf(11, 2), healAt = wf(11, 3) + 4, crowdAt = wf(11, 5);
	const healed = f >= healAt;
	const jump = healed ? Math.abs(Math.sin((f - healAt) * 0.28)) * 70 : 0;
	const zOut = ease(f, crowdAt - 2, crowdAt + 14, 1, 0.78, Easing.inOut(Easing.cubic));
	const UP: Arm = [165, -10];
	return (
		<AbsoluteFill>
			<Bg src="lab.jpg" dur={dur} zoom={[1.12, 1.04]} tint={healed ? undefined : '#d6ebc8'} />
			<Stage zoom={zOut} cx={540} cy={1500}>
				<SvgLayer>
					{f >= crowdAt && Array.from({length: 14}).map((_, i) => {
						const row = i < 7 ? 0 : 1;
						const cx = (row ? 40 : -60) + (i % 7) * 190 + (row ? 50 : 0);
						const cy = FLOOR - 300 + row * 70;
						const p = pop(f, crowdAt + (i % 7) * 2 + row * 3);
						const jj = Math.abs(Math.sin((f + i * 7) * 0.3)) * 40 * p;
						return <Character key={i} x={cx} y={cy - jj} s={0.42 * p} frame={f} coat={['#ffadad', '#ffd6a5', '#caffbf', '#9bf6ff', '#bdb2ff', '#fdffb6', '#ffc6ff'][i % 7]} shirt="#fff" hair={(['messy', 'side', 'bald', 'grey'] as const)[i % 4]} hairColor={['#3b2416', '#7a4a20', '#222', '#999'][i % 4]} expr="happy" armL={[160, -10]} armR={[160, -10]} seed={i + 2} shadow={0.25} />;
					})}
					<Character x={540} y={FLOOR - jump} s={1.32} frame={f} {...DOC} expr={healed ? 'happy' : 'sick'} headTint={healed ? undefined : '#d4efc2'}
						armR={healed ? UP : poseAt(f, [[0, [20, 10]], [pillAt, [150, 104]], [dur, [150, 104]]])} armL={healed ? UP : [14, 8]}
						handR={!healed && f >= pillAt - 6 ? <g transform="rotate(-30)"><rect x={-26} y={-12} width={52} height={24} rx={12} fill="#fff" stroke={INK} strokeWidth={5} /><rect x={0} y={-12} width={26} height={24} rx={0} fill="#e63946" stroke={INK} strokeWidth={5} /></g> : null} />
					<Confetti f={f} start={healAt} n={60} />
					<Tag text="ANTIBIÓTICOS" x={540} y={380} f={f} at={pillAt} bg="#ffffff" rot={-4} size={64} />
				</SvgLayer>
			</Stage>
			<Vignette />
		</AbsoluteFill>
	);
};

// ---------------- Escena 12: Premio Nobel ----------------
export const S12: React.FC<{dur: number}> = ({dur}) => {
	const {f} = useLocal();
	const nobelAt = wf(12, 13);
	const z = ease(f, 0, dur, 1.25, 1.0, Easing.inOut(Easing.sin));
	const UP: Arm = [168, -14];
	return (
		<AbsoluteFill>
			<Bg src="escenario.jpg" dur={dur} zoom={[1.15, 1.05]} />
			<AbsoluteFill style={{background: 'radial-gradient(ellipse 30% 70% at 50% 20%, rgba(255,240,200,0.35), rgba(0,0,0,0) 70%)', mixBlendMode: 'screen'}} />
			<Stage zoom={z} cx={540} cy={1200}>
				<SvgLayer>
					<ellipse cx={540} cy={FLOOR + 10} rx={300} ry={60} fill="#fff4c8" opacity={0.35} filter="url(#soft)" />
					<Character x={540} y={FLOOR} s={1.34} frame={f} {...DOC} coat="#1e1e26" shirt="#ffffff" tie={undefined} bowtie medal={f >= nobelAt - 4}
						expr={f >= nobelAt ? 'happy' : 'smug'} armL={f >= nobelAt ? UP : [14, 8]} armR={poseAt(f, [[0, [20, 10]], [nobelAt - 4, [20, 10]], [nobelAt + 2, UP], [dur, UP]])} />
					{f < nobelAt && <Tag text="21 AÑOS DESPUÉS" x={540} y={360} f={f} at={wf(12, 1)} bg="#fff" rot={-4} size={58} />}
					<Tag text="PREMIO NOBEL 2005" x={540} y={400} f={f} at={nobelAt} bg="#f6c343" rot={3} size={66} />
					<Confetti f={f} start={nobelAt} n={90} seed={8} />
					<Sparkle x={460} y={1000} f={f} at={nobelAt + 2} s={0.8} />
				</SvgLayer>
			</Stage>
			<Vignette strength={0.5} />
		</AbsoluteFill>
	);
};

export const ALL = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12];
