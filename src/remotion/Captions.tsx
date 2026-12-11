import React from 'react';
import { spring, useCurrentFrame, useVideoConfig } from 'remotion';
import type { NicheStyle } from './styles';
import type { Word } from './types';

/** Subtítulos por grupos de 3 palabras, sincronizados con la narración. */
export const Captions: React.FC<{ words: Word[]; s: NicheStyle }> = ({ words, s }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!words.length) return null;

  const GROUP = 3;
  const groups: Word[][] = [];
  for (let i = 0; i < words.length; i += GROUP) groups.push(words.slice(i, i + GROUP));
  const g = groups.find((grp) => frame >= grp[0].start && frame < grp[grp.length - 1].end);
  if (!g) return null;

  const enter = spring({ frame: frame - g[0].start, fps, config: { damping: 12 } });
  const { primary, text, bg1 } = s.palette;

  return (
    <div style={{ position: 'absolute', top: 1200, height: 240, left: 60, width: 960, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
      <div
        style={{
          display: 'flex',
          flexWrap: 'wrap',
          justifyContent: 'center',
          gap: '6px 18px',
          transform: `scale(${s.captionStyle === 'pop' ? 0.8 + 0.2 * enter : 1})`,
          background: s.captionStyle === 'box' ? 'rgba(0,0,0,0.6)' : 'transparent',
          padding: s.captionStyle === 'box' ? '18px 30px' : 0,
          borderRadius: 22,
        }}
      >
        {g.map((w, i) => {
          const active = frame >= w.start && frame < w.end;
          const said = frame >= w.start;
          let color = text;
          let bg = 'transparent';
          if (s.captionStyle === 'karaoke') color = said ? primary : `${text}99`;
          else if (s.captionStyle === 'box' && active) {
            bg = primary;
            color = bg1;
          } else if (active) color = primary;
          return (
            <span
              key={i}
              style={{
                fontFamily: 'Montserrat',
                fontWeight: 900,
                fontSize: 72,
                color,
                background: bg,
                borderRadius: 12,
                padding: bg === 'transparent' ? 0 : '0 12px',
                textTransform: 'uppercase',
                WebkitTextStroke: s.captionStyle === 'box' ? undefined : '3px rgba(0,0,0,0.85)',
                paintOrder: 'stroke fill',
                textShadow: '0 6px 18px rgba(0,0,0,0.6)',
              }}
            >
              {w.text}
            </span>
          );
        })}
      </div>
    </div>
  );
};
