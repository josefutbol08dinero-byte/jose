import React from 'react';
import {AbsoluteFill, Audio, Composition, Sequence, staticFile, useCurrentFrame, interpolate} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/montserrat/900.css';
import timing from '../timing2.json';
import {SHOTS, END} from './shots2';

// Subtítulos estilo referencia: una palabra, minúsculas tal cual se dice, con puntuación
const Captions2: React.FC = () => {
	const f = useCurrentFrame();
	const t = f / 30;
	let cur: {w: string; s: number} | null = null;
	for (const s of timing.scenes) {
		if (t < s.start - 0.05 || t > s.end + 0.15) continue;
		for (const w of s.words) if (t >= w.s - 0.03) cur = w;
	}
	if (!cur) return null;
	const local = f - Math.round(cur.s * 30);
	const sc = interpolate(local, [0, 2, 5], [0.82, 1.07, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
	const word = cur.w.replace(/^[¿¡]+/, '').replace(/\.\.\./g, '…');
	return (
		<AbsoluteFill style={{pointerEvents: 'none'}}>
			<div style={{position: 'absolute', top: 1300, width: 1080, textAlign: 'center', transform: `scale(${sc})`}}>
				<span style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 92, color: '#fff', WebkitTextStroke: '17px #000', paintOrder: 'stroke fill', textShadow: '0 8px 0 rgba(0,0,0,0.5)'}}>{word}</span>
			</div>
		</AbsoluteFill>
	);
};

const Short02: React.FC = () => (
	<AbsoluteFill style={{background: '#000'}}>
		{SHOTS.map((s, i) => {
			const to = i + 1 < SHOTS.length ? SHOTS[i + 1].from : END;
			const dur = to - s.from;
			const C = s.C;
			return <Sequence key={i} from={s.from} durationInFrames={dur} name={`Plano ${i + 1}`}><C dur={dur} t0={s.from} /></Sequence>;
		})}
		<Captions2 />
		<Audio src={staticFile('voz2.wav')} />
		<Audio src={staticFile('mix_fx2.wav')} />
	</AbsoluteFill>
);

export const Root2: React.FC = () => <Composition id="Short02" component={Short02} durationInFrames={END} fps={30} width={1080} height={1920} />;
