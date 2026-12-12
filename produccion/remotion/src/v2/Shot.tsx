import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {Actor, ActorLayer, Canvas3D, CamKey, Finish, Proj, Svg, buildCam, camAt, makeProj} from './engine';

export type ShotProps = {
	dur: number; cam: CamKey[]; shake?: (f: number) => number; hand?: number;
	set: (f: number) => React.ReactNode; light: string;
	actors?: (f: number, P: Proj) => Actor[];
	between?: (f: number, P: Proj) => {z: number; node: React.ReactNode}[];
	under?: (f: number, P: Proj) => React.ReactNode;
	fg3d?: (f: number) => React.ReactNode;
	over?: (f: number, P: Proj) => React.ReactNode;
	bgStyle?: (f: number) => React.CSSProperties;
	vignette?: number; warm?: number;
};

export const Shot: React.FC<ShotProps> = (p) => {
	const f = useCurrentFrame();
	const c = camAt(f, p.cam, p.shake?.(f) ?? 0, p.hand ?? 1);
	const P = makeProj(buildCam(c));
	return (
		<AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
			<Canvas3D c={c} style={p.bgStyle?.(f)}>{p.set(f)}</Canvas3D>
			<Svg>
				{p.under?.(f, P)}
				<ActorLayer actors={p.actors?.(f, P) ?? []} P={P} f={f} light={p.light} between={p.between?.(f, P)} />
			</Svg>
			{p.fg3d && <Canvas3D c={c} transparent shadows={false}>{p.fg3d(f)}</Canvas3D>}
			{p.over && <Svg>{p.over(f, P)}</Svg>}
			<Finish vignette={p.vignette} warm={p.warm} />
		</AbsoluteFill>
	);
};
