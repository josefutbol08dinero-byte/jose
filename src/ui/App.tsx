import React, { useCallback, useEffect, useState } from 'react';
import { api, type Settings, type State } from './api';
import type { NicheStyle } from '../remotion/styles';
import { Crear } from './pages/Crear';
import { Guiones } from './pages/Guiones';
import { Produccion } from './pages/Produccion';
import { Ajustes } from './pages/Ajustes';

export type Page = 'crear' | 'guiones' | 'produccion' | 'ajustes';

export interface Ctx {
  styles: NicheStyle[];
  state: State;
  settings: Settings | null;
  refresh: () => Promise<void>;
  setSettings: (s: Settings) => void;
  notify: (msg: string, bad?: boolean) => void;
  go: (p: Page) => void;
}

const EMPTY: State = { batches: [], videos: [], current: null, favorites: [], defaultVoiceByStyle: {} };

export const App: React.FC = () => {
  const [page, setPage] = useState<Page>('crear');
  const [styles, setStyles] = useState<NicheStyle[]>([]);
  const [state, setState] = useState<State>(EMPTY);
  const [settings, setSettings] = useState<Settings | null>(null);
  const [toast, setToast] = useState<{ msg: string; bad: boolean } | null>(null);
  const [offline, setOffline] = useState(false);

  const refresh = useCallback(async () => {
    try {
      setState(await api.state());
      setOffline(false);
    } catch {
      setOffline(true);
    }
  }, []);

  useEffect(() => {
    void api.styles().then(setStyles).catch(() => setOffline(true));
    void api.settings().then(setSettings).catch(() => undefined);
    void refresh();
    const t = setInterval(() => void refresh(), 2500);
    return () => clearInterval(t);
  }, [refresh]);

  const notify = useCallback((msg: string, bad = false) => {
    setToast({ msg, bad });
    window.setTimeout(() => setToast(null), bad ? 7000 : 3500);
  }, []);

  const pending = state.videos.filter((v) => v.status === 'pendiente').length;
  const working = state.videos.filter((v) => ['aprobado', 'voz', 'renderizando'].includes(v.status)).length;
  const current = state.videos.find((v) => v.id === state.current);
  const ctx: Ctx = { styles, state, settings, refresh, setSettings, notify, go: setPage };

  const nav: { id: Page; n: string; label: string; badge?: number }[] = [
    { id: 'crear', n: '1', label: 'Crear videos' },
    { id: 'guiones', n: '2', label: 'Aprobar guiones', badge: pending },
    { id: 'produccion', n: '3', label: 'Producción', badge: working },
  ];

  return (
    <div className="app">
      <nav className="rail" aria-label="Secciones">
        <div className="brand">
          Fábrica de Videos
          <small>Shorts verticales con IA</small>
        </div>
        {nav.map((n) => (
          <button key={n.id} className={`navbtn ${page === n.id ? 'on' : ''}`} onClick={() => setPage(n.id)}>
            <span className="n">{n.n}</span>
            {n.label}
            {n.badge ? <span className="badge">{n.badge}</span> : null}
          </button>
        ))}
        <div className="spacer" />
        <button className={`navbtn ${page === 'ajustes' ? 'on' : ''}`} onClick={() => setPage('ajustes')}>
          <span className="n">⚙</span>
          Ajustes
        </button>
        <div className="live">
          {current ? (
            <>
              <span className="rec" />
              <b>{current.step}</b>
              <br />
              {current.script?.title ?? current.topic}
            </>
          ) : working ? (
            <>En cola: {working}</>
          ) : (
            <>La fábrica está libre</>
          )}
        </div>
      </nav>
      <main>
        {offline ? (
          <div className="notice bad">
            No hay conexión con el servidor. Abre la fábrica con <b>Iniciar Fábrica.bat</b> y recarga esta página.
          </div>
        ) : null}
        {page === 'crear' && <Crear ctx={ctx} />}
        {page === 'guiones' && <Guiones ctx={ctx} />}
        {page === 'produccion' && <Produccion ctx={ctx} />}
        {page === 'ajustes' && <Ajustes ctx={ctx} />}
      </main>
      {toast ? (
        <div className={`toast ${toast.bad ? 'bad' : ''}`} role="status">
          {toast.msg}
        </div>
      ) : null}
    </div>
  );
};
