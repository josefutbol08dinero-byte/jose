import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {Actor, ActorLayer, Canvas3D, CamKey, Finish, Proj, Svg, buildCam, camAt, makeProj, screenOf} from './engine';
import {ActorSprites, KeyLight} from './sprite';

export type ShotProps = {
	dur: number; cam: CamKey[]; shake?: (f: number) => number; hand?: number;
	set: (f: number) => React.ReactNode; light: string;
	actors?: (f: number, P: Proj) => Actor[];
	between?: (f: number, P: Proj) => {z: number; node: React.ReactNode}[];
	under?: (f: number, P: Proj) => React.ReactNode;
	fg3d?: (f: number) => React.ReactNode;
	over?: (f: number, P: Proj) => React.ReactNode;
	bgStyle?: (f: number) => React.CSSProperties;
	vignette?: number; warm?: number; flat?: boolean; keyLight?: number;
};

export const Shot: React.FC<ShotProps> = (p) => {
	const f = useCurrentFrame();
	const c = camAt(f, p.cam, p.shake?.(f) ?? 0, p.hand ?? 1);
	const P = makeProj(buildCam(c));
	const actors = p.actors?.(f, P) ?? [];
	if (p.flat) return (
		<AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
			<Canvas3D c={c} style={p.bgStyle?.(f)}>{p.set(f)}</Canvas3D>
			<Svg>
				{p.under?.(f, P)}
				<ActorLayer actors={actors} P={P} f={f} light={p.light} between={p.between?.(f, P)} />
			</Svg>
			{p.fg3d && <Canvas3D c={c} transparent shadows={false}>{p.fg3d(f)}</Canvas3D>}
			{p.over && <Svg>{p.over(f, P)}</Svg>}
			<Finish vignette={p.vignette ?? 0.3} warm={p.warm} />
		</AbsoluteFill>
	);
	const att = actors.map((a) => {
		const sc = screenOf(a, P);
		if (!sc || (!a.after && !a.before)) return null;
		const lift = (a.jump ?? 0) * sc.s;
		return <g key={a.id}>{a.before?.({...sc, y: sc.y - lift})}{a.after?.({...sc, y: sc.y - lift})}</g>;
	});
	return (
		<AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
			<Canvas3D c={c} style={actors.length ? undefined : p.bgStyle?.(f)}>{p.set(f)}<ActorSprites actors={actors} f={f} light={p.light} c={c} />{p.keyLight !== 0 && <KeyLight c={c} i={p.keyLight ?? 3.2} />}</Canvas3D>
			{p.under && <Svg>{p.under(f, P)}</Svg>}
			<Svg>{att}</Svg>
			{p.fg3d && <Canvas3D c={c} transparent shadows={false}>{p.fg3d(f)}</Canvas3D>}
			{p.over && <Svg>{p.over(f, P)}</Svg>}
			<Finish vignette={p.vignette ?? 0.3} warm={p.warm} />
		</AbsoluteFill>
	);
};
