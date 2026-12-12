import React from 'react';
import {AbsoluteFill, Audio, Composition, Img, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import '@fontsource/montserrat/900.css';
import words from './cityWords.json';

// Prueba de 5 s: escena renderizada en Blender (calle 3D realista + personaje 2D) + subtítulos + voz + sonido del taxi
const Caption: React.FC = () => {
	const f = useCurrentFrame();
	const t = f / 30;
	let cur: {w: string; s: number} | null = null;
	for (const w of words.words) if (t >= w.s - 0.03 && t < words.words[words.words.length - 1].e + 0.4) cur = w;
	if (!cur) return null;
	const local = f - Math.round(cur.s * 30);
	const sc = interpolate(local, [0, 2, 5], [0.82, 1.07, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
	return (
		<AbsoluteFill style={{pointerEvents: 'none'}}>
			<div style={{position: 'absolute', top: 1250, width: 1080, textAlign: 'center', transform: `scale(${sc})`}}>
				<span style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 70, color: '#fff', WebkitTextStroke: '13px #000', paintOrder: 'stroke fill', textShadow: '0 6px 0 rgba(0,0,0,0.45)'}}>{cur.w.replace(/^[¿¡]+/, '')}</span>
			</div>
		</AbsoluteFill>
	);
};
const City: React.FC = () => {
	const f = useCurrentFrame();
	return (
		<AbsoluteFill style={{background: '#000'}}>
			<Img src={staticFile(`city/f${String(f + 1).padStart(4, '0')}.png`)} style={{width: 1080, height: 1920, objectFit: 'cover'}} />
			<Caption />
			<Sequence from={Math.round(words.off * 30)}><Audio src={staticFile('city/voz.wav')} /></Sequence>
			<Audio src={staticFile('city/taxi.wav')} volume={0.55} />
		</AbsoluteFill>
	);
};
export const CityRoot: React.FC = () => <Composition id="CityTest" component={City} durationInFrames={150} fps={30} width={1080} height={1920} />;
