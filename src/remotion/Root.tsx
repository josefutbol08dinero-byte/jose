import React from 'react';
import { Composition } from 'remotion';
import { Short, totalFrames } from './Short';
import { demoProps } from './demo';
import { FPS, HEIGHT, WIDTH, type ShortProps } from './types';

export const RemotionRoot: React.FC = () => (
  <Composition
    id="Short"
    component={Short}
    width={WIDTH}
    height={HEIGHT}
    fps={FPS}
    durationInFrames={300}
    defaultProps={demoProps('explicador') as ShortProps}
    calculateMetadata={({ props }) => ({ durationInFrames: totalFrames(props as ShortProps) })}
  />
);
