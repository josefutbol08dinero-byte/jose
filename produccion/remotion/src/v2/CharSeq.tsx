import React from 'react';
import {Composition, useCurrentFrame} from 'remotion';
import {Character, LightDefs} from './rig2';
import {poseAt} from './fx2';

// Secuencia PNG transparente de un personaje para usarla dentro de Blender
const BX0 = -420, BY0 = -860, BW = 840, BH = 1010, K = 1.6;
const Officer: React.FC = () => {
	const f = useCurrentFrame();
	return (
		<svg width={BW * K} height={BH * K} viewBox={`${BX0} ${BY0} ${BW} ${BH}`}>
			<LightDefs />
			<Character x={0} y={0} s={1} frame={f} outfit="suit" base="#2c3e66" shirt="#e9eef2" tie="#1d2a44" shoes="#111" hair="side" hairColor="#2a1a10"
				cap="#22325a" vest seed={4} talk={f < 70 || (f > 100 && f < 140)} expr={f < 95 ? 'determined' : 'smug'} look={f < 60 ? 0.3 : 0}
				armR={poseAt(f, [[0, [12, 8]], [38, [12, 8]], [48, [150, -40]], [100, [150, -40]], [112, [20, -60]], [150, [20, -60]]])}
				armL={poseAt(f, [[0, [-10, -6]], [100, [-10, -6]], [112, [-20, -90]], [150, [-20, -90]]])} />
		</svg>
	);
};
export const CharRoot: React.FC = () => <Composition id="Officer" component={Officer} durationInFrames={150} fps={30} width={Math.round(BW * K)} height={Math.round(BH * K)} />;
