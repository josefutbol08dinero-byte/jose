import React, { useEffect, useState } from 'react';
import { api, type Script, type Video } from '../api';
import type { Ctx } from '../App';

const BLOCK_NAMES: Record<string, string> = {
  hook: 'Gancho',
  kinetic: 'Frase animada',
  list: 'Lista',
  counter: 'Cifra',
  bars: 'Gráfico',
  timeline: 'Línea de tiempo',
  versus: 'Comparación',
  quote: 'Cita',
  fact: 'Dato',
  icons: 'Íconos',
  location: 'Lugar',
  cta: 'Cierre',
};

const onScreen = (b: Script['scenes'][number]['block']) =>
  [b.prefix && b.number != null ? `${b.prefix}${b.number}${b.suffix ?? ''}` : b.number != null ? `${b.number}${b.suffix ?? ''}` : null, b.title, b.left && b.right ? `${b.left} vs ${b.right}` : null, ...(b.items ?? [])]
    .filter(Boolean)
    .join(' · ');

const ScriptCard: React.FC<{ v: Video; ctx: Ctx }> = ({ v, ctx }) => {
  const [editing, setEditing] = useState(false);
  const [draft, setDraft] = useState<Script | null>(v.script);
  const [comment, setComment] = useState('');
  const [busy, setBusy] = useState<string | null>(null);
  const style = ctx.styles.find((s) => s.id === v.styleId);
  useEffect(() => {
    if (!editing) setDraft(v.script);
  }, [v.script, editing]);

  const run = async (label: string, fn: () => Promise<unknown>, ok?: string) => {
    setBusy(label);
    try {
      await fn();
      if (ok) ctx.notify(ok);
      await ctx.refresh();
    } catch (e) {
      ctx.notify((e as Error).message, true);
    } finally {
      setBusy(null);
    }
  };

  if (v.status === 'generando')
    return (
      <div className="card">
        <div className="card-head">
          <div className="grow">
            <h3>{v.topic}</h3>
            <span className="muted small">{v.step}…</span>
          </div>
          <span className="chip generando">Escribiendo</span>
        </div>
      </div>
    );

  const script = editing ? draft : v.script;
  if (!script)
    return (
      <div className="card">
        <div className="card-head">
          <div className="grow">
            <h3>{v.topic}</h3>
            <span className="small" style={{ color: 'var(--bad)' }}>
              {v.error}
            </span>
          </div>
          <button className="btn" onClick={() => void run('rw', () => api.rewrite(v.id, comment))} disabled={!!busy}>
            {busy ? 'Escribiendo…' : 'Escribir de nuevo'}
          </button>
        </div>
      </div>
    );

  return (
    <div className="card">
      <div className="card-head">
        <div className="grow">
          {editing ? (
            <input type="text" value={draft?.title ?? ''} onChange={(e) => setDraft({ ...draft!, title: e.target.value })} />
          ) : (
            <h3>{script.title}</h3>
          )}
          <span className="muted small">
            {style?.emoji} {style?.name} · Voz: {v.voiceName} · {script.scenes.length} escenas · ~
            {Math.round(script.scenes.reduce((a, s) => a + s.narration.split(/\s+/).length, 0) / 2.6)} s
          </span>
        </div>
        <span className="chip pendiente">Por aprobar</span>
      </div>

      <ol className="scenes">
        {script.scenes.map((sc, i) => (
          <li key={i}>
            <span className="blocktype">{BLOCK_NAMES[sc.block.type] ?? sc.block.type}</span>
            <div>
              {editing ? (
                <textarea
                  value={sc.narration}
                  onChange={(e) => {
                    const scenes = draft!.scenes.map((x, k) => (k === i ? { ...x, narration: e.target.value } : x));
                    setDraft({ ...draft!, scenes });
                  }}
                />
              ) : (
                <div>{sc.narration}</div>
              )}
              <div className="screen">En pantalla: {onScreen(sc.block) || '—'}</div>
            </div>
          </li>
        ))}
      </ol>
      <p className="small muted" style={{ margin: '12px 0 0' }}>
        {script.description} {script.hashtags.join(' ')}
      </p>

      <div className="card-actions">
        {editing ? (
          <>
            <button
              className="btn primary"
              disabled={!!busy}
              onClick={() =>
                void run('save', async () => {
                  await api.saveScript(v.id, draft!);
                  setEditing(false);
                }, 'Cambios guardados')
              }
            >
              Guardar cambios
            </button>
            <button className="btn ghost" onClick={() => (setEditing(false), setDraft(v.script))}>
              Cancelar
            </button>
          </>
        ) : (
          <>
            <button className="btn primary" disabled={!!busy} onClick={() => void run('ok', () => api.approve(v.id), 'Aprobado: pasa a producción')}>
              Aprobar
            </button>
            <button className="btn" onClick={() => (setDraft(v.script), setEditing(true))}>
              Editar texto
            </button>
            <input
              className="grow"
              type="text"
              placeholder="¿Qué cambio? Ej.: gancho más fuerte, menos datos"
              value={comment}
              onChange={(e) => setComment(e.target.value)}
            />
            <button className="btn" disabled={!!busy} onClick={() => void run('rw', () => api.rewrite(v.id, comment), 'Guion reescrito')}>
              {busy === 'rw' ? 'Reescribiendo…' : 'Reescribir'}
            </button>
            <button className="btn ghost danger" disabled={!!busy} onClick={() => void run('del', () => api.discard(v.id), 'Descartado')}>
              Descartar
            </button>
          </>
        )}
      </div>
    </div>
  );
};

export const Guiones: React.FC<{ ctx: Ctx }> = ({ ctx }) => {
  const list = ctx.state.videos.filter((v) => v.status === 'pendiente' || v.status === 'generando' || (v.status === 'error' && !v.script));
  const pending = list.filter((v) => v.status === 'pendiente').length;
  return (
    <>
      <div className="row" style={{ justifyContent: 'space-between', alignItems: 'flex-start' }}>
        <div>
          <h1>Aprobar guiones</h1>
          <p className="lead">Lee cada guion, edítalo o pide cambios. Al aprobarlo entra a la cola de producción.</p>
        </div>
        {pending > 1 ? (
          <button
            className="btn primary"
            onClick={() =>
              void api
                .approveAll()
                .then(() => ctx.refresh())
                .then(() => ctx.notify(`${pending} guiones aprobados`))
            }
          >
            Aprobar los {pending}
          </button>
        ) : null}
      </div>
      {list.length ? (
        <div className="cards">
          {list.map((v) => (
            <ScriptCard key={v.id} v={v} ctx={ctx} />
          ))}
        </div>
      ) : (
        <div className="empty">
          No hay guiones esperando.{' '}
          <button className="btn" onClick={() => ctx.go('crear')}>
            Crear videos
          </button>
        </div>
      )}
    </>
  );
};
