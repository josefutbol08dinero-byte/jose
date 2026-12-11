import React, { useEffect, useMemo, useState } from 'react';
import { Player } from '@remotion/player';
import { Short, totalFrames } from '../../remotion/Short';
import { demoProps } from '../../remotion/demo';
import { FPS, HEIGHT, WIDTH } from '../../remotion/types';
import type { NicheStyle } from '../../remotion/styles';
import { api, type Voice } from '../api';
import type { Ctx } from '../App';

const StylePhone: React.FC<{ style: NicheStyle; playing: boolean }> = ({ style, playing }) => {
  const props = useMemo(() => demoProps(style.id), [style.id]);
  return (
    <div className="phone">
      <Player
        component={Short}
        inputProps={props}
        durationInFrames={totalFrames(props)}
        fps={FPS}
        compositionWidth={WIDTH}
        compositionHeight={HEIGHT}
        style={{ width: '100%', height: '100%' }}
        autoPlay={playing}
        loop
        initialFrame={30}
        controls={false}
        clickToPlay={false}
        key={playing ? 'p' : 's'}
      />
    </div>
  );
};

export const Crear: React.FC<{ ctx: Ctx }> = ({ ctx }) => {
  const { styles, settings, state, notify } = ctx;
  const [styleId, setStyleId] = useState<string | null>(null);
  const [hover, setHover] = useState<string | null>(null);
  const style = styles.find((s) => s.id === styleId) ?? null;

  // voz
  const [voices, setVoices] = useState<Voice[]>([]);
  const [loadingVoices, setLoadingVoices] = useState(false);
  const [voiceQuery, setVoiceQuery] = useState('');
  const [voice, setVoice] = useState<{ id: string; name: string } | null>(null);
  const [previews, setPreviews] = useState<Record<string, string>>({});
  const [previewing, setPreviewing] = useState<string | null>(null);

  // temas
  const [count, setCount] = useState(10);
  const [topicsText, setTopicsText] = useState('');
  const [instructions, setInstructions] = useState('');
  const [autoApprove, setAutoApprove] = useState(false);
  const [suggesting, setSuggesting] = useState(false);
  const [creating, setCreating] = useState(false);

  const loadVoices = async (sid: string, q = '') => {
    setLoadingVoices(true);
    try {
      setVoices(await api.voices(sid, q));
    } catch (e) {
      notify((e as Error).message, true);
    } finally {
      setLoadingVoices(false);
    }
  };

  useEffect(() => {
    if (!styleId) return;
    const def = state.defaultVoiceByStyle[styleId];
    setVoice(def ?? null);
    setVoiceQuery('');
    void loadVoices(styleId);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [styleId]);

  const favoritesHere = state.favorites.filter((f) => !styleId || f.styleIds.includes(styleId) || f.styleIds.length === 0);

  const tryVoice = async (v: { id: string; name: string }) => {
    if (!style) return;
    setPreviewing(v.id);
    try {
      const text = topicsText.split('\n').find(Boolean) || style.sampleTopics[0];
      const { url } = await api.preview(v.id, `${text}. Quédate hasta el final, porque esto te va a sorprender.`);
      setPreviews((p) => ({ ...p, [v.id]: url }));
    } catch (e) {
      notify((e as Error).message, true);
    } finally {
      setPreviewing(null);
    }
  };

  const chooseVoice = async (v: { id: string; name: string; sampleUrl?: string | null }) => {
    setVoice({ id: v.id, name: v.name });
    if (!styleId) return;
    try {
      await api.favorite({ id: v.id, name: v.name, styleId, sampleUrl: v.sampleUrl, makeDefault: true });
      await ctx.refresh();
    } catch {
      /* no es crítico */
    }
  };

  const suggest = async () => {
    if (!style) return;
    setSuggesting(true);
    try {
      const t = await api.topics(style.id, count, instructions);
      setTopicsText(t.join('\n'));
    } catch (e) {
      notify((e as Error).message, true);
    } finally {
      setSuggesting(false);
    }
  };

  const topics = topicsText
    .split('\n')
    .map((t) => t.trim())
    .filter(Boolean);

  const create = async () => {
    if (!style || !voice) return;
    setCreating(true);
    try {
      await api.createBatch({ styleId: style.id, voiceId: voice.id, voiceName: voice.name, instructions, topics, autoApprove });
      notify(
        autoApprove
          ? `Escribiendo ${topics.length} guiones. Pasarán solos a producción.`
          : `Escribiendo ${topics.length} guiones. Te avisamos en "Aprobar guiones".`,
      );
      setTopicsText('');
      await ctx.refresh();
      ctx.go(autoApprove ? 'produccion' : 'guiones');
    } catch (e) {
      notify((e as Error).message, true);
    } finally {
      setCreating(false);
    }
  };

  const missingKeys = settings && (!settings.hasAnthropicKey || !settings.hasFishKey);

  return (
    <>
      <h1>Crear videos</h1>
      <p className="lead">Elige un nicho y una voz, escribe los temas y la fábrica hace el resto: guion, voz, animación y video listo para subir.</p>

      {missingKeys ? (
        <div className="notice">
          Falta {!settings.hasAnthropicKey ? 'la clave de Claude' : ''}
          {!settings.hasAnthropicKey && !settings.hasFishKey ? ' y ' : ''}
          {!settings.hasFishKey ? 'la clave de Fish Audio' : ''}.{' '}
          <button className="btn ghost small" onClick={() => ctx.go('ajustes')}>
            Ir a Ajustes
          </button>
        </div>
      ) : null}

      <section className="step">
        <div className="step-head">
          <span className="num">1</span>
          <h2>Nicho</h2>
          {style ? <span className="pick">{style.name}</span> : null}
        </div>
        <div className="niches">
          {styles.map((s) => (
            <button
              key={s.id}
              className={`niche ${styleId === s.id ? 'on' : ''}`}
              onClick={() => setStyleId(s.id)}
              onMouseEnter={() => setHover(s.id)}
              onMouseLeave={() => setHover(null)}
              aria-pressed={styleId === s.id}
            >
              <StylePhone style={s} playing={hover === s.id || styleId === s.id} />
              <div className="meta">
                <h3>
                  {s.emoji} {s.name}
                </h3>
                <p>{s.niches.slice(0, 3).join(', ')}</p>
              </div>
            </button>
          ))}
        </div>
        {style ? (
          <div className="detail">
            <div>
              <p>{style.description}</p>
              <p className="muted small">Canales de referencia que están creciendo: {style.examples.join(', ')}</p>
              <div className="swatches" aria-label="Colores del estilo">
                {Object.values(style.palette).map((c) => (
                  <span key={c} style={{ background: c }} />
                ))}
              </div>
            </div>
            <div>
              <p className="small muted">Ideas de temas</p>
              <ul style={{ margin: 0, paddingLeft: 18 }}>
                {style.sampleTopics.map((t) => (
                  <li key={t}>{t}</li>
                ))}
              </ul>
            </div>
          </div>
        ) : null}
      </section>

      {style ? (
        <section className="step">
          <div className="step-head">
            <span className="num">2</span>
            <h2>Voz</h2>
            {voice ? <span className="pick">Elegida: {voice.name}</span> : null}
          </div>
          <p className="muted" style={{ marginTop: -6 }}>
            Te propongo voces de narrador que encajan con {style.name.toLowerCase()}. Escucha la muestra o pruébala con tu propio tema.
          </p>

          {favoritesHere.length ? (
            <>
              <h3 style={{ margin: '14px 0 8px' }}>Tus voces</h3>
              <div className="row" style={{ marginBottom: 18 }}>
                {favoritesHere.map((f) => (
                  <button key={f.id} className={`btn ${voice?.id === f.id ? 'primary' : ''}`} onClick={() => void chooseVoice(f)}>
                    {f.name}
                  </button>
                ))}
              </div>
            </>
          ) : null}

          <form
            className="row"
            style={{ marginBottom: 16 }}
            onSubmit={(e) => {
              e.preventDefault();
              void loadVoices(style.id, voiceQuery);
            }}
          >
            <input
              type="text"
              placeholder="Buscar otra voz (ej. grave, mujer, documental)"
              value={voiceQuery}
              onChange={(e) => setVoiceQuery(e.target.value)}
              style={{ maxWidth: 380 }}
            />
            <button className="btn" type="submit" disabled={loadingVoices}>
              {loadingVoices ? 'Buscando…' : 'Buscar voces'}
            </button>
          </form>

          <div className="voices">
            {voices.map((v) => (
              <div key={v.id} className={`voice ${voice?.id === v.id ? 'on' : ''}`}>
                <div className="row" style={{ justifyContent: 'space-between' }}>
                  <h3>{v.name}</h3>
                  <span className="small muted">{v.uses.toLocaleString('es')} usos</span>
                </div>
                {v.tags.length ? (
                  <div className="tags">
                    {v.tags.slice(0, 6).map((t) => (
                      <span className="tag" key={t}>
                        {t}
                      </span>
                    ))}
                  </div>
                ) : null}
                {previews[v.id] ? (
                  <audio controls autoPlay src={previews[v.id]} />
                ) : v.sampleUrl ? (
                  <audio controls preload="none" src={v.sampleUrl} />
                ) : null}
                <div className="row">
                  <button className="btn" onClick={() => void tryVoice(v)} disabled={previewing === v.id}>
                    {previewing === v.id ? 'Generando…' : 'Probar con mi tema'}
                  </button>
                  <button className={`btn ${voice?.id === v.id ? 'primary' : ''}`} onClick={() => void chooseVoice(v)}>
                    {voice?.id === v.id ? 'Voz elegida' : 'Usar esta voz'}
                  </button>
                </div>
              </div>
            ))}
            {!voices.length && !loadingVoices ? <div className="empty">No encontré voces. Prueba otra búsqueda.</div> : null}
          </div>
        </section>
      ) : null}

      {style && voice ? (
        <section className="step">
          <div className="step-head">
            <span className="num">3</span>
            <h2>Temas</h2>
            <span className="pick">{topics.length} videos</span>
          </div>
          <div className="field">
            <label htmlFor="instr">Instrucciones para los guiones (opcional)</label>
            <textarea
              id="instr"
              value={instructions}
              onChange={(e) => setInstructions(e.target.value)}
              placeholder="Ej.: enfócate en datos de Latinoamérica, termina siempre con una pregunta, no menciones marcas."
              style={{ minHeight: 70 }}
            />
          </div>
          <div className="row" style={{ marginBottom: 12 }}>
            <label htmlFor="count">Cantidad</label>
            <input id="count" type="number" min={1} max={20} value={count} onChange={(e) => setCount(Number(e.target.value) || 1)} style={{ width: 90 }} />
            <button className="btn" onClick={() => void suggest()} disabled={suggesting}>
              {suggesting ? 'Pensando temas…' : `Sugerir ${count} temas con IA`}
            </button>
          </div>
          <div className="field">
            <label htmlFor="topics">Un tema por línea</label>
            <textarea
              id="topics"
              value={topicsText}
              onChange={(e) => setTopicsText(e.target.value)}
              placeholder={style.sampleTopics.join('\n')}
              style={{ minHeight: 220 }}
            />
          </div>
          <label className="check" style={{ marginBottom: 22 }}>
            <input type="checkbox" checked={autoApprove} onChange={(e) => setAutoApprove(e.target.checked)} />
            <span>
              Aprobar automáticamente
              <br />
              <span className="small muted">Los guiones pasan directo a producción sin que los revises.</span>
            </span>
          </label>
          <button className="btn primary big" disabled={!topics.length || creating} onClick={() => void create()}>
            {creating ? 'Enviando…' : `Crear ${topics.length || ''} video${topics.length === 1 ? '' : 's'}`}
          </button>
        </section>
      ) : null}
    </>
  );
};
