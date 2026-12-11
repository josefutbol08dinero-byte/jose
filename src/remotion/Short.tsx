import React from 'react';
import { AbsoluteFill, Audio, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { linearTiming, TransitionSeries, type TransitionPresentation } from '@remotion/transitions';
import { fade } from '@remotion/transitions/fade';
import { slide } from '@remotion/transitions/slide';
import { wipe } from '@remotion/transitions/wipe';
import './fonts';
import { Background } from './Background';
import { BlockView } from './blocks/Blocks';
import { Captions } from './Captions';
import { getStyle, type NicheStyle } from './styles';
import { TRANSITION_FRAMES, type ShortProps } from './types';

// eslint-disable-next-line @typescript-eslint/no-explicit-any
const presentation = (s: NicheStyle, i: number): TransitionPresentation<any> => {
  switch (s.transition) {
    case 'fade':
      return fade();
    case 'wipe':
      return wipe({ direction: i % 2 ? 'from-left' : 'from-right' });
    case 'zoom':
      return slide({ direction: i % 2 ? 'from-bottom' : 'from-top' });
    case 'slide':
    default:
      return slide({ direction: i % 2 ? 'from-left' : 'from-right' });
  }
};

const ProgressBar: React.FC<{ s: NicheStyle }> = ({ s }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const w = interpolate(frame, [0, durationInFrames - 1], [0, 100], { extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill style={{ top: 0, height: 12 }}>
      <div style={{ width: `${w}%`, height: '100%', background: s.palette.primary, boxShadow: `0 0 20px ${s.palette.primary}` }} />
    </AbsoluteFill>
  );
};

export const Short: React.FC<ShortProps> = ({ styleId, scenes, musicUrl, musicVolume = 0.12, showCaptions = true }) => {
  const s = getStyle(styleId);
  return (
    <AbsoluteFill style={{ backgroundColor: s.palette.bg1 }}>
      <Background s={s} />
      <TransitionSeries>
        {scenes.flatMap((sc, i) => {
          const items = [
            <TransitionSeries.Sequence key={`s${i}`} durationInFrames={sc.durationInFrames}>
              <AbsoluteFill>
                <BlockView block={sc.block} s={s} dur={sc.durationInFrames} />
                {showCaptions ? <Captions words={sc.words} s={s} /> : null}
                {sc.audioUrl ? <Audio src={sc.audioUrl} /> : null}
              </AbsoluteFill>
            </TransitionSeries.Sequence>,
          ];
          if (i < scenes.length - 1) {
            items.push(
              <TransitionSeries.Transition
                key={`t${i}`}
                presentation={presentation(s, i)}
                timing={linearTiming({ durationInFrames: TRANSITION_FRAMES })}
              />,
            );
          }
          return items;
        })}
      </TransitionSeries>
      <ProgressBar s={s} />
      {musicUrl ? <Audio src={musicUrl} volume={musicVolume} loop /> : null}
    </AbsoluteFill>
  );
};

export const totalFrames = (p: ShortProps) =>
  Math.max(30, p.scenes.reduce((a, sc) => a + sc.durationInFrames, 0) - Math.max(0, p.scenes.length - 1) * TRANSITION_FRAMES);
