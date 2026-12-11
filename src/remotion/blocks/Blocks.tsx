import React from 'react';
import { interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import type { NicheStyle } from '../styles';
import type { Block } from '../types';

export interface BlockProps {
  block: Block;
  s: NicheStyle;
  /** duración de la escena en frames */
  dur: number;
}

// ---------- utilidades ----------

const useIn = (delay = 0, damping = 14) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: frame - delay, fps, config: { damping, mass: 0.8 } });
};

const T = (s: NicheStyle, text?: string | null) => (s.uppercaseTitles ? (text ?? '').toUpperCase() : text ?? '');

/** Zona útil del Short: deja libre arriba y abajo (subtítulos + interfaz de YouTube). */
const Stage: React.FC<{ children: React.ReactNode; gap?: number }> = ({ children, gap = 40 }) => (
  <div
    style={{
      position: 'absolute',
      top: 190,
      height: 980,
      left: 70,
      width: 940,
      display: 'flex',
      flexDirection: 'column',
      justifyContent: 'center',
      alignItems: 'center',
      gap,
    }}
  >
    {children}
  </div>
);

/** Reduce el tamaño de letra cuando el texto es largo, para que nunca se salga. */
export const fit = (text: string | null | undefined, base: number, maxChars = 14) => {
  const words = (text ?? '').split(/\s+/);
  const longest = Math.max(1, ...words.map((w) => w.length));
  const total = (text ?? '').length;
  let size = base;
  if (longest > maxChars) size = Math.min(size, (base * maxChars) / longest);
  if (total > 40) size = Math.min(size, base * Math.sqrt(40 / total));
  return Math.round(size);
};

const Heading: React.FC<{ s: NicheStyle; text?: string | null; size?: number; delay?: number; color?: string }> = ({
  s,
  text,
  size = 96,
  delay = 0,
  color,
}) => {
  const p = useIn(delay);
  if (!text) return null;
  return (
    <div
      style={{
        fontFamily: s.headingFont,
        fontWeight: 900,
        fontSize: fit(text, size),
        lineHeight: 1.05,
        maxWidth: '100%',
        overflowWrap: 'break-word',
        color: color ?? s.palette.text,
        textAlign: 'center',
        transform: `translateY(${(1 - p) * 60}px) scale(${0.9 + p * 0.1})`,
        opacity: p,
        textShadow: '0 6px 30px rgba(0,0,0,0.45)',
        letterSpacing: s.uppercaseTitles ? 2 : 0,
      }}
    >
      {T(s, text)}
    </div>
  );
};

const Sub: React.FC<{ s: NicheStyle; text?: string | null; delay?: number; size?: number }> = ({ s, text, delay = 8, size = 46 }) => {
  const p = useIn(delay);
  if (!text) return null;
  return (
    <div
      style={{
        fontFamily: s.bodyFont,
        fontWeight: 600,
        fontSize: size,
        color: s.palette.muted,
        textAlign: 'center',
        opacity: p,
        transform: `translateY(${(1 - p) * 30}px)`,
        lineHeight: 1.25,
      }}
    >
      {text}
    </div>
  );
};

const Card: React.FC<{ s: NicheStyle; children: React.ReactNode; delay?: number; style?: React.CSSProperties }> = ({
  s,
  children,
  delay = 0,
  style,
}) => {
  const p = useIn(delay);
  return (
    <div
      style={{
        background: 'rgba(255,255,255,0.07)',
        border: `3px solid ${s.palette.primary}55`,
        borderRadius: 36,
        padding: '34px 40px',
        boxShadow: `0 20px 60px rgba(0,0,0,0.35), inset 0 0 40px ${s.palette.primary}12`,
        opacity: p,
        transform: `translateY(${(1 - p) * 50}px) scale(${0.92 + 0.08 * p})`,
        width: '100%',
        ...style,
      }}
    >
      {children}
    </div>
  );
};

const Emoji: React.FC<{ e?: string | null; size?: number; delay?: number }> = ({ e, size = 200, delay = 0 }) => {
  const frame = useCurrentFrame();
  const p = useIn(delay, 9);
  if (!e) return null;
  return (
    <div
      style={{
        fontSize: size,
        transform: `scale(${p}) rotate(${Math.sin(frame / 12) * 4}deg)`,
        filter: 'drop-shadow(0 12px 25px rgba(0,0,0,0.5))',
        lineHeight: 1,
      }}
    >
      {e}
    </div>
  );
};

// ---------- bloques ----------

const Hook: React.FC<BlockProps> = ({ block, s }) => {
  const frame = useCurrentFrame();
  const pulse = 1 + Math.sin(frame / 6) * 0.015;
  return (
    <Stage>
      <Emoji e={block.emoji} size={180} />
      <div style={{ transform: `scale(${pulse})` }}>
        <Heading s={s} text={block.title} size={120} color={s.palette.primary} />
      </div>
      <Sub s={s} text={block.subtitle} delay={10} size={52} />
    </Stage>
  );
};

const Kinetic: React.FC<BlockProps> = ({ block, s, dur }) => {
  const frame = useCurrentFrame();
  const text = T(s, block.title || block.subtitle || '');
  const words = text.split(/\s+/).filter(Boolean);
  const per = Math.max(3, Math.min(9, Math.floor((dur * 0.6) / Math.max(1, words.length))));
  return (
    <Stage>
      <Emoji e={block.emoji} size={140} />
      <div style={{ display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: '10px 24px' }}>
        {words.map((w, i) => {
          const local = frame - i * per;
          const p = interpolate(local, [0, 6], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
          const highlight = i % 4 === 1;
          return (
            <span
              key={i}
              style={{
                fontFamily: s.headingFont,
                fontWeight: 900,
                fontSize: fit(text, 104, 11),
                color: highlight ? s.palette.primary : s.palette.text,
                opacity: p,
                transform: `translateY(${(1 - p) * 40}px)`,
                display: 'inline-block',
                textShadow: '0 6px 24px rgba(0,0,0,0.5)',
              }}
            >
              {w}
            </span>
          );
        })}
      </div>
      <Sub s={s} text={block.title && block.subtitle ? block.subtitle : null} delay={words.length * per} />
    </Stage>
  );
};

const List: React.FC<BlockProps> = ({ block, s, dur }) => {
  const items = (block.items ?? []).slice(0, 5);
  const step = Math.max(6, Math.floor((dur * 0.55) / Math.max(1, items.length)));
  return (
    <Stage gap={26}>
      <Heading s={s} text={block.title} size={84} />
      {items.map((it, i) => (
        <Card key={i} s={s} delay={8 + i * step} style={{ display: 'flex', alignItems: 'center', gap: 30, padding: '24px 34px' }}>
          <div
            style={{
              minWidth: 92,
              height: 92,
              borderRadius: 46,
              background: s.palette.primary,
              color: s.palette.bg1,
              fontFamily: s.headingFont,
              fontWeight: 900,
              fontSize: 56,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
            }}
          >
            {i + 1}
          </div>
          <div style={{ fontFamily: s.bodyFont, fontWeight: 700, fontSize: 50, color: s.palette.text, lineHeight: 1.15 }}>{it}</div>
        </Card>
      ))}
    </Stage>
  );
};

const Counter: React.FC<BlockProps> = ({ block, s, dur }) => {
  const frame = useCurrentFrame();
  const target = block.number ?? 0;
  const p = interpolate(frame, [4, Math.max(10, Math.min(dur * 0.6, 45))], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: (t) => 1 - Math.pow(1 - t, 3),
  });
  const decimals = Number.isInteger(target) ? 0 : 1;
  const value = (target * p).toLocaleString('es-ES', { minimumFractionDigits: decimals, maximumFractionDigits: decimals });
  return (
    <Stage>
      <Emoji e={block.emoji} size={150} />
      <div
        style={{
          fontFamily: s.headingFont,
          fontWeight: 900,
          fontSize: value.length > 9 ? 130 : 190,
          color: s.palette.primary,
          textShadow: `0 0 50px ${s.palette.primary}66`,
          textAlign: 'center',
          lineHeight: 1,
        }}
      >
        {block.prefix ?? ''}
        {value}
        {block.suffix ?? ''}
      </div>
      <Heading s={s} text={block.title} size={70} delay={10} />
      <Sub s={s} text={block.subtitle} delay={16} />
    </Stage>
  );
};

const Bars: React.FC<BlockProps> = ({ block, s }) => {
  const frame = useCurrentFrame();
  const bars = (block.bars ?? []).slice(0, 5);
  const max = Math.max(1, ...bars.map((b) => b.value));
  return (
    <Stage gap={30}>
      <Heading s={s} text={block.title} size={78} />
      <div style={{ width: '100%', display: 'flex', flexDirection: 'column', gap: 26 }}>
        {bars.map((b, i) => {
          const p = interpolate(frame, [8 + i * 6, 30 + i * 6], [0, 1], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
            easing: (t) => 1 - Math.pow(1 - t, 3),
          });
          return (
            <div key={i}>
              <div style={{ fontFamily: s.bodyFont, fontWeight: 700, fontSize: 40, color: s.palette.text, marginBottom: 8 }}>
                {b.label}
              </div>
              <div style={{ height: 70, background: 'rgba(255,255,255,0.08)', borderRadius: 18, overflow: 'hidden' }}>
                <div
                  style={{
                    width: `${(b.value / max) * 100 * p}%`,
                    height: '100%',
                    background: i === 0 ? s.palette.primary : s.palette.accent,
                    borderRadius: 18,
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'flex-end',
                    paddingRight: 18,
                    fontFamily: s.headingFont,
                    fontWeight: 900,
                    fontSize: 38,
                    color: s.palette.bg1,
                  }}
                >
                  {p > 0.6 ? Math.round(b.value * p).toLocaleString('es-ES') : ''}
                </div>
              </div>
            </div>
          );
        })}
      </div>
      <Sub s={s} text={block.subtitle} delay={30} />
    </Stage>
  );
};

const Timeline: React.FC<BlockProps> = ({ block, s, dur }) => {
  const frame = useCurrentFrame();
  const ev = (block.events ?? []).slice(0, 4);
  const step = Math.max(8, Math.floor((dur * 0.6) / Math.max(1, ev.length)));
  const line = interpolate(frame, [0, step * ev.length], [0, 100], { extrapolateRight: 'clamp' });
  return (
    <Stage gap={30}>
      <Heading s={s} text={block.title} size={78} />
      <div style={{ position: 'relative', width: '100%', paddingLeft: 70 }}>
        <div
          style={{
            position: 'absolute',
            left: 26,
            top: 10,
            width: 8,
            height: `${line}%`,
            background: s.palette.primary,
            borderRadius: 4,
          }}
        />
        {ev.map((e, i) => (
          <Card key={i} s={s} delay={i * step} style={{ marginBottom: 26, position: 'relative', padding: '22px 30px' }}>
            <div
              style={{
                position: 'absolute',
                left: -66,
                top: 30,
                width: 36,
                height: 36,
                borderRadius: 18,
                background: s.palette.accent,
                border: `6px solid ${s.palette.bg1}`,
              }}
            />
            <div style={{ fontFamily: s.headingFont, fontWeight: 900, fontSize: 52, color: s.palette.primary }}>{e.year}</div>
            <div style={{ fontFamily: s.bodyFont, fontWeight: 600, fontSize: 40, color: s.palette.text, lineHeight: 1.2 }}>{e.text}</div>
          </Card>
        ))}
      </div>
    </Stage>
  );
};

const Versus: React.FC<BlockProps> = ({ block, s }) => {
  const frame = useCurrentFrame();
  const vs = useIn(14, 8);
  const side = (text: string | null | undefined, color: string, delay: number) => (
    <Card s={s} delay={delay} style={{ borderColor: color, textAlign: 'center', padding: '50px 30px' }}>
      <div style={{ fontFamily: s.headingFont, fontWeight: 900, fontSize: fit(text, 72, 12), color, lineHeight: 1.1 }}>{T(s, text)}</div>
    </Card>
  );
  return (
    <Stage gap={24}>
      <Heading s={s} text={block.title} size={70} />
      {side(block.left, s.palette.primary, 4)}
      <div
        style={{
          fontFamily: s.headingFont,
          fontWeight: 900,
          fontSize: 110,
          color: s.palette.text,
          transform: `scale(${vs * (1 + Math.sin(frame / 5) * 0.05)})`,
        }}
      >
        VS
      </div>
      {side(block.right, s.palette.accent, 10)}
      <Sub s={s} text={block.subtitle} delay={22} />
    </Stage>
  );
};

const Quote: React.FC<BlockProps> = ({ block, s }) => {
  const p = useIn(0);
  return (
    <Stage>
      <div style={{ fontFamily: 'Georgia, serif', fontSize: 260, color: s.palette.accent, lineHeight: 0.6, opacity: p }}>“</div>
      <div
        style={{
          fontFamily: s.headingFont,
          fontWeight: 700,
          fontSize: fit(block.title, 76, 16),
          color: s.palette.text,
          textAlign: 'center',
          lineHeight: 1.2,
          opacity: p,
          transform: `scale(${0.94 + 0.06 * p})`,
        }}
      >
        {block.title}
      </div>
      <Sub s={s} text={block.author ? `— ${block.author}` : null} delay={14} size={50} />
    </Stage>
  );
};

const Fact: React.FC<BlockProps> = ({ block, s }) => (
  <Stage>
    <Card s={s} style={{ textAlign: 'center', padding: '50px 44px' }}>
      <div
        style={{
          display: 'inline-block',
          background: s.palette.primary,
          color: s.palette.bg1,
          fontFamily: s.headingFont,
          fontWeight: 900,
          fontSize: 44,
          padding: '10px 30px',
          borderRadius: 999,
          marginBottom: 30,
        }}
      >
        {T(s, block.subtitle || '¿Sabías que…?')}
      </div>
      <Emoji e={block.emoji} size={150} delay={6} />
      <div style={{ fontFamily: s.bodyFont, fontWeight: 800, fontSize: fit(block.title, 64, 16), color: s.palette.text, lineHeight: 1.2, marginTop: 24 }}>
        {block.title}
      </div>
    </Card>
  </Stage>
);

const Icons: React.FC<BlockProps> = ({ block, s, dur }) => {
  const icons = (block.icons ?? []).slice(0, 4);
  const step = Math.max(6, Math.floor((dur * 0.5) / Math.max(1, icons.length)));
  return (
    <Stage gap={34}>
      <Heading s={s} text={block.title} size={80} />
      <div style={{ display: 'grid', gridTemplateColumns: icons.length > 2 ? '1fr 1fr' : '1fr', gap: 30, width: '100%' }}>
        {icons.map((ic, i) => (
          <Card key={i} s={s} delay={8 + i * step} style={{ textAlign: 'center', padding: '34px 20px' }}>
            <div style={{ fontSize: 130, lineHeight: 1 }}>{ic.emoji}</div>
            <div style={{ fontFamily: s.bodyFont, fontWeight: 800, fontSize: 42, color: s.palette.text, marginTop: 16 }}>{ic.label}</div>
          </Card>
        ))}
      </div>
    </Stage>
  );
};

const Location: React.FC<BlockProps> = ({ block, s }) => {
  const frame = useCurrentFrame();
  const drop = useIn(4, 7);
  const ring = (frame % 40) / 40;
  return (
    <Stage>
      <div style={{ position: 'relative', width: 420, height: 420, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        {[0, 0.5].map((o) => {
          const r = (ring + o) % 1;
          return (
            <div
              key={o}
              style={{
                position: 'absolute',
                width: 420 * r,
                height: 420 * r,
                borderRadius: '50%',
                border: `6px solid ${s.palette.primary}`,
                opacity: 1 - r,
              }}
            />
          );
        })}
        <div style={{ fontSize: 220, transform: `translateY(${(1 - drop) * -300}px)` }}>{block.emoji || '📍'}</div>
      </div>
      <Heading s={s} text={block.title} size={110} color={s.palette.primary} delay={8} />
      <Sub s={s} text={block.subtitle} delay={14} size={50} />
    </Stage>
  );
};

const Cta: React.FC<BlockProps> = ({ block, s }) => {
  const frame = useCurrentFrame();
  const p = useIn(6, 8);
  return (
    <Stage>
      <Heading s={s} text={block.title || '¿Te sorprendió?'} size={96} />
      <Sub s={s} text={block.subtitle || 'Síguenos para más'} delay={6} size={54} />
      <div
        style={{
          marginTop: 30,
          background: '#ff0033',
          color: '#fff',
          fontFamily: 'Montserrat',
          fontWeight: 900,
          fontSize: 64,
          padding: '28px 70px',
          borderRadius: 24,
          transform: `scale(${p * (1 + Math.sin(frame / 5) * 0.04)})`,
          boxShadow: '0 20px 50px rgba(255,0,51,0.45)',
        }}
      >
        🔔 SUSCRÍBETE
      </div>
    </Stage>
  );
};

const MAP: Record<string, React.FC<BlockProps>> = {
  hook: Hook,
  kinetic: Kinetic,
  list: List,
  counter: Counter,
  bars: Bars,
  timeline: Timeline,
  versus: Versus,
  quote: Quote,
  fact: Fact,
  icons: Icons,
  location: Location,
  cta: Cta,
};

export const BlockView: React.FC<BlockProps> = (props) => {
  const C = MAP[props.block.type] ?? Kinetic;
  return <C {...props} />;
};
