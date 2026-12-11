import React, { useEffect, useState } from 'react';
import { api, type Settings } from '../api';
import type { Ctx } from '../App';

export const Ajustes: React.FC<{ ctx: Ctx }> = ({ ctx }) => {
  const [s, setS] = useState<Settings | null>(ctx.settings);
  const [saving, setSaving] = useState(false);
  useEffect(() => setS(ctx.settings), [ctx.settings]);
  if (!s) return <p className="muted">Cargando…</p>;

  const set = <K extends keyof Settings>(k: K, v: Settings[K]) => setS({ ...s, [k]: v });

  const save = async () => {
    setSaving(true);
    try {
      const out = await api.saveSettings(s);
      ctx.setSettings(out);
      ctx.notify('Ajustes guardados');
    } catch (e) {
      ctx.notify((e as Error).message, true);
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="settings">
      <h1>Ajustes</h1>
      <p className="lead">Las claves se guardan solo en tu computador, en la carpeta “datos”.</p>

      <section>
        <h2>Claude (guiones)</h2>
        <div className="field">
          <label htmlFor="ak">Clave de API de Anthropic</label>
          <input id="ak" type="password" value={s.anthropicKey} onChange={(e) => set('anthropicKey', e.target.value)} placeholder="sk-ant-…" />
          <span className="hint">Créala en console.anthropic.com → API Keys. Se cobra por uso: cada guion cuesta centavos.</span>
        </div>
        <div className="field">
          <label htmlFor="cm">Modelo</label>
          <select id="cm" value={s.claudeModel} onChange={(e) => set('claudeModel', e.target.value)}>
            <option value="claude-opus-5-5">Claude Opus 5.5 — mejor calidad (recomendado)</option>
            <option value="claude-sonnet-5-5">Claude Sonnet 5.5 — más económico</option>
            <option value="claude-haiku-5-5">Claude Haiku 5.5 — el más barato</option>
          </select>
        </div>
        <div className="field">
          <label htmlFor="ce">Esfuerzo de razonamiento</label>
          <select id="ce" value={s.claudeEffort} onChange={(e) => set('claudeEffort', e.target.value as Settings['claudeEffort'])}>
            <option value="low">Bajo — más rápido y barato</option>
            <option value="medium">Medio (recomendado)</option>
            <option value="high">Alto — guiones más trabajados</option>
          </select>
        </div>
      </section>

      <section>
        <h2>Fish Audio (voz)</h2>
        <div className="field">
          <label htmlFor="fk">Clave de API de Fish Audio</label>
          <input id="fk" type="password" value={s.fishKey} onChange={(e) => set('fishKey', e.target.value)} />
          <span className="hint">Créala en fish.audio → Developers → API Keys.</span>
        </div>
        <div className="field">
          <label htmlFor="fm">Modelo de voz</label>
          <select id="fm" value={s.fishModel} onChange={(e) => set('fishModel', e.target.value)}>
            <option value="s2.1-pro-free">s2.1-pro-free — gratis</option>
            <option value="s2.1-pro">s2.1-pro — de pago (requiere crédito de API)</option>
            <option value="s1">s1 — de pago (requiere crédito de API)</option>
          </select>
          <span className="hint">El crédito de API de Fish Audio es aparte de la suscripción.</span>
        </div>
      </section>

      <section>
        <h2>Videos</h2>
        <div className="field">
          <label htmlFor="od">Carpeta donde se guardan los videos</label>
          <input id="od" type="text" value={s.outputDir} onChange={(e) => set('outputDir', e.target.value)} />
        </div>
        <div className="field">
          <label htmlFor="mv">Volumen de la música de fondo: {Math.round(s.musicVolume * 100)}%</label>
          <input id="mv" type="range" min={0} max={0.5} step={0.01} value={s.musicVolume} onChange={(e) => set('musicVolume', Number(e.target.value))} />
          <span className="hint">
            Pon tus canciones (mp3) en la carpeta “musica”. Para una música por nicho, crea subcarpetas con el nombre del nicho: explicador, finanzas,
            mentalidad, ranking, misterio, tecnologia, geopolitica. Usa música sin derechos, como la Biblioteca de audio de YouTube.
          </span>
        </div>
        <label className="check" style={{ marginBottom: 16 }}>
          <input type="checkbox" checked={s.showCaptions} onChange={(e) => set('showCaptions', e.target.checked)} />
          <span>Subtítulos animados</span>
        </label>
        <div className="field">
          <label htmlFor="rc">Núcleos para renderizar</label>
          <input
            id="rc"
            type="number"
            min={1}
            max={32}
            value={s.renderConcurrency ?? ''}
            placeholder="Automático"
            onChange={(e) => set('renderConcurrency', e.target.value ? Number(e.target.value) : null)}
            style={{ width: 160 }}
          />
          <span className="hint">Déjalo vacío para usar la mitad de los núcleos de tu PC.</span>
        </div>
      </section>

      <button className="btn primary big" onClick={() => void save()} disabled={saving}>
        {saving ? 'Guardando…' : 'Guardar ajustes'}
      </button>
    </div>
  );
};
