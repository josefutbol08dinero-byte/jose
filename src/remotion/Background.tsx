import React, { useMemo } from 'react';
import { AbsoluteFill, random, useCurrentFrame } from 'remotion';
import type { NicheStyle } from './styles';

export const Background: React.FC<{ s: NicheStyle }> = ({ s }) => {
  const frame = useCurrentFrame();
  const { bg1, bg2, primary, accent } = s.palette;
  const angle = 160 + Math.sin(frame / 90) * 20;

  const dots = useMemo(
    () =>
      new Array(60).fill(0).map((_, i) => ({
        x: random(`x${i}`) * 1080,
        y: random(`y${i}`) * 1920,
        r: 2 + random(`r${i}`) * 5,
        sp: 0.3 + random(`s${i}`) * 1.2,
      })),
    [],
  );

  let layer: React.ReactNode = null;
  switch (s.background) {
    case 'grid': {
      const off = (frame * 1.5) % 90;
      layer = (
        <AbsoluteFill
          style={{
            backgroundImage: `linear-gradient(${primary}14 2px, transparent 2px), linear-gradient(90deg, ${primary}14 2px, transparent 2px)`,
            backgroundSize: '90px 90px',
            backgroundPosition: `0 ${off}px`,
            maskImage: 'radial-gradient(ellipse at center, black 30%, transparent 80%)',
          }}
        />
      );
      break;
    }
    case 'particles':
    case 'stars': {
      layer = (
        <svg width={1080} height={1920} style={{ position: 'absolute' }}>
          {dots.map((d, i) => {
            const y = (d.y - frame * d.sp * (s.background === 'stars' ? 0.6 : 2) + 1920) % 1920;
            const tw = 0.4 + 0.6 * Math.abs(Math.sin(frame / 20 + i));
            return <circle key={i} cx={d.x} cy={y} r={d.r} fill={i % 3 ? primary : accent} opacity={tw * 0.7} />;
          })}
        </svg>
      );
      break;
    }
    case 'rays': {
      layer = (
        <AbsoluteFill
          style={{
            background: `repeating-conic-gradient(from ${frame * 0.6}deg at 50% 40%, ${primary}22 0deg 10deg, transparent 10deg 20deg)`,
            maskImage: 'radial-gradient(circle at 50% 40%, black 10%, transparent 75%)',
          }}
        />
      );
      break;
    }
    case 'noise': {
      const seed = Math.floor(frame / 2);
      layer = (
        <>
          <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 35%, ${accent}22, transparent 60%)` }} />
          <svg width={1080} height={1920} style={{ position: 'absolute', opacity: 0.12 }}>
            <filter id="n">
              <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={seed} />
            </filter>
            <rect width="100%" height="100%" filter="url(#n)" />
          </svg>
          <AbsoluteFill style={{ background: 'radial-gradient(circle, transparent 40%, rgba(0,0,0,0.75) 100%)' }} />
        </>
      );
      break;
    }
    case 'paper': {
      const flicker = 0.85 + random(`f${Math.floor(frame / 3)}`) * 0.15;
      layer = (
        <>
          <svg width={1080} height={1920} style={{ position: 'absolute', opacity: 0.18 }}>
            <filter id="p">
              <feTurbulence type="turbulence" baseFrequency="0.02" numOctaves="3" seed={3} />
            </filter>
            <rect width="100%" height="100%" filter="url(#p)" />
          </svg>
          <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 40%, ${primary}18, transparent 55%)`, opacity: flicker }} />
          <AbsoluteFill style={{ background: 'radial-gradient(circle, transparent 35%, rgba(0,0,0,0.85) 100%)' }} />
        </>
      );
      break;
    }
    case 'gradient':
    default: {
      const x = 50 + Math.sin(frame / 60) * 25;
      layer = (
        <AbsoluteFill
          style={{
            background: `radial-gradient(circle at ${x}% 30%, ${primary}30, transparent 50%), radial-gradient(circle at ${100 - x}% 80%, ${accent}26, transparent 50%)`,
          }}
        />
      );
    }
  }

  return (
    <AbsoluteFill style={{ background: `linear-gradient(${angle}deg, ${bg1}, ${bg2})` }}>
      {layer}
    </AbsoluteFill>
  );
};
