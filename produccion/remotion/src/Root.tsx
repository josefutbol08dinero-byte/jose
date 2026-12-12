import React from 'react';
import {AbsoluteFill, Audio, Composition, Sequence, staticFile} from 'remotion';
import '@fontsource/montserrat/800.css';
import '@fontsource/montserrat/900.css';
import {ALL} from './scenes';
import {Captions, Grain, sceneStartF, sceneEndF, SCENES, FPS, W, H} from './lib';

const DURATION = sceneEndF(SCENES.length);

const Short01: React.FC = () => (
	<AbsoluteFill style={{background: '#000'}}>
		{ALL.map((S, idx) => {
			const i = idx + 1;
			const from = idx === 0 ? 0 : sceneStartF(i);
			const dur = sceneEndF(i) - from;
			return (
				<Sequence key={i} from={from} durationInFrames={dur} name={`Escena ${i}`}>
					<S dur={dur} />
				</Sequence>
			);
		})}
		<Captions />
		<Grain />
		<Audio src={staticFile('voz.wav')} />
		{/* música y efectos: se añaden si existen */}
		<Audio src={staticFile('mix_fx.wav')} volume={1} />
	</AbsoluteFill>
);

export const Root: React.FC = () => (
	<Composition id="Short01" component={Short01} durationInFrames={DURATION} fps={FPS} width={W} height={H} />
);
