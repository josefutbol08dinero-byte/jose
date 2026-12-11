import React from 'react';
import { api, type Video } from '../api';
import type { Ctx } from '../App';

const LABEL: Record<string, string> = {
  aprobado: 'En cola',
  voz: 'Voz',
  renderizando: 'Renderizando',
  listo: 'Listo',
  error: 'Error',
};

const copy = async (text: string, ctx: Ctx, what: string) => {
  try {
    await navigator.clipboard.writeText(text);
    ctx.notify(`${what} copiado`);
  } catch {
    ctx.notify('No se pudo copiar', true);
  }
};

const act = (ctx: Ctx, fn: () => Promise<unknown>, ok?: string) =>
  void fn()
    .then(() => ctx.refresh())
    .then(() => ok && ctx.notify(ok))
    .catch((e: Error) => ctx.notify(e.message, true));

const Done: React.FC<{ v: Video; ctx: Ctx }> = ({ v, ctx }) => {
  const s = v.script!;
  const file = `/api/videos/${v.id}/file/video.mp4`;
  return (
    <div className="done">
      <video src={`${file}?v=${encodeURIComponent(v.updatedAt)}#t=1.5`} controls preload="metadata" />
      <h3>{s.title}</h3>
      <div className="row">
        <a className="btn primary" href={`${file}?download=1`}>
          Descargar
        </a>
        <button className="btn" onClick={() => act(ctx, () => api.open(v.id))}>
          Abrir carpeta
        </button>
      </div>
      <div className="row">
        <button className="btn ghost small" onClick={() => void copy(s.title, ctx, 'Título')}>
          Copiar título
        </button>
        <button className="btn ghost small" onClick={() => void copy(`${s.description}\n\n${s.hashtags.join(' ')}`, ctx, 'Descripción')}>
          Copiar descripción
        </button>
      </div>
    </div>
  );
};

export const Produccion: React.FC<{ ctx: Ctx }> = ({ ctx }) => {
  const vids = ctx.state.videos;
  const working = vids.filter((v) => ['aprobado', 'voz', 'renderizando'].includes(v.status));
  // la cola se procesa en orden de creación
  working.sort((a, b) => a.createdAt.localeCompare(b.createdAt));
  const failed = vids.filter((v) => v.status === 'error' && v.script);
  const done = vids.filter((v) => v.status === 'listo');

  return (
    <>
      <h1>Producción</h1>
      <p className="lead">
        Los videos aprobados se producen uno tras otro: voz, animación y render. Cada uno queda en su carpeta con el MP4 y un archivo con título, descripción y
        hashtags.
      </p>

      <h2>En proceso ({working.length})</h2>
      {working.length ? (
        <div className="queue">
          {working.map((v) => (
            <div className="qrow" key={v.id}>
              <div>
                <h3>{v.script?.title ?? v.topic}</h3>
                <span className="small muted">voz {v.voiceName}</span>
              </div>
              <div>
                <span className={`chip ${v.status}`}>{v.id === ctx.state.current ? v.step : LABEL[v.status]}</span>
                {v.id === ctx.state.current ? (
                  <div className="bar" aria-label={`Progreso ${v.progress}%`}>
                    <div style={{ width: `${v.progress}%` }} />
                  </div>
                ) : null}
              </div>
              <div />
            </div>
          ))}
        </div>
      ) : (
        <div className="empty">Nada en proceso. Aprueba guiones para empezar.</div>
      )}

      {failed.length ? (
        <>
          <h2>Con errores ({failed.length})</h2>
          <div className="queue">
            {failed.map((v) => (
              <div className="qrow" key={v.id}>
                <div>
                  <h3>{v.script?.title ?? v.topic}</h3>
                  <span className="small" style={{ color: 'var(--bad)' }}>
                    {v.error}
                  </span>
                </div>
                <span className="chip error">Error</span>
                <div className="row">
                  <button className="btn" onClick={() => act(ctx, () => api.retry(v.id), 'Vuelve a la cola')}>
                    Reintentar
                  </button>
                  <button className="btn ghost danger" onClick={() => act(ctx, () => api.remove(v.id))}>
                    Borrar
                  </button>
                </div>
              </div>
            ))}
          </div>
        </>
      ) : null}

      <h2>Listos para subir ({done.length})</h2>
      {done.length ? (
        <div className="done-grid">
          {done.map((v) => (
            <Done key={v.id} v={v} ctx={ctx} />
          ))}
        </div>
      ) : (
        <div className="empty">Aquí aparecerán tus videos terminados.</div>
      )}
    </>
  );
};
