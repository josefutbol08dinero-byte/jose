import React from 'react';
import {Composition} from 'remotion';
import {Shot} from './Shot';
import {Lab, Aula, Stage} from './sets';

const DOC = {outfit: 'labcoat' as const, base: '#e8973a', tie: '#2f5fb0', hair: 'messy' as const, hairColor: '#5a3825', seed: 1};
const T1: React.FC = () => <Shot dur={60} light="lit-lab" cam={[{f: 0, pos: [0, 1.5, 3.2], tgt: [0, 1.1, -2], fov: 50}, {f: 60, pos: [0.8, 1.3, 2.4], tgt: [0, 1.1, -2], fov: 50}]} set={(f) => <Lab f={f} />}
	actors={(f) => [{id: 'd', at: [0, 0, -1], ...DOC, expr: 'determined', armR: [160, -20]}, {id: 'o', at: [-1.3, 0, -2], outfit: 'suit', base: '#7b2d26', hair: 'grey', hairColor: '#ddd', mustache: true, tie: '#e0c23a', expr: 'skeptic', seed: 3, armL: [-22, -112], armR: [-22, -112]}]} />;
const T2: React.FC = () => <Shot dur={60} light="lit-aula" cam={[{f: 0, pos: [0, 1.7, 1.8], tgt: [0, 1.6, -5], fov: 55}]} set={(f) => <Aula f={f} />} actors={() => [{id: 'd', at: [0, 0, -2.5], ...DOC}]} />;
const T3: React.FC = () => <Shot dur={60} light="lit-aula" cam={[{f: 0, pos: [0, 1.6, -2], tgt: [0, 2.5, 8], fov: 60}]} set={(f) => <Aula f={f} />} />;
const T4: React.FC = () => <Shot dur={60} light="lit-stage" cam={[{f: 0, pos: [0, 1.6, 6], tgt: [0, 2, 0], fov: 50}]} set={(f) => <Stage f={f} />} actors={() => [{id: 'd', at: [0, 0, 0.2], ...DOC, outfit: 'tux', base: '#1e1e26', medal: true, expr: 'happy'}]} />;
export const TestRoot: React.FC = () => <>
	<Composition id="T1" component={T1} durationInFrames={60} fps={30} width={1080} height={1920} />
	<Composition id="T2" component={T2} durationInFrames={60} fps={30} width={1080} height={1920} />
	<Composition id="T3" component={T3} durationInFrames={60} fps={30} width={1080} height={1920} />
	<Composition id="T4" component={T4} durationInFrames={60} fps={30} width={1080} height={1920} />
</>;
