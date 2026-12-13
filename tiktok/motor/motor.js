// Motor de línea de tiempo: escenas ancladas a frases de la narración
(function () {
  const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]/g, '');
  let SUBS, CHUNKS, SC, END;
  function find(phrase, from) {
    const p = phrase.split(/\s+/).map(norm).filter(Boolean);
    for (let i = from; i < SUBS.length; i++) {
      let ok = true;
      for (let k = 0; k < p.length; k++) if (!SUBS[i + k] || norm(SUBS[i + k].w) !== p[k]) { ok = false; break; }
      if (ok) return i;
    }
    throw new Error('Frase no encontrada: ' + phrase);
  }
  window.setup = function (subs, topo, end) {
    SUBS = subs; CHUNKS = L.buildChunks(subs); L.setWorld(topo);
    let idx = 0;
    SC = ESCENAS.map((s, k) => {
      const i = k === 0 ? 0 : find(s.at, idx); idx = i;
      const start = k === 0 ? 0 : Math.max(0, SUBS[i].s - (s.lead ?? 0.05));
      const at = (ph) => { const j = find(ph, i); return SUBS[j].s - start; };
      return Object.assign({}, s, { start, at, i });
    });
    SC.forEach((s, k) => s.end = k + 1 < SC.length ? SC[k + 1].start : end);
    END = end;
    return SC.map(s => [s.at, +s.start.toFixed(2)]);
  };
  window.renderAt = function (t) {
    let k = SC.findIndex(s => t >= s.start && t < s.end); if (k < 0) k = SC.length - 1;
    const s = SC[k], lt = t - s.start, dur = s.end - s.start;
    let svg = L.defs();
    const z = s.zoom === false ? 1 : 1 + 0.035 * L.clamp(lt / dur);
    svg += `<g filter="url(#wob)"><g transform="translate(540,1500) scale(${z.toFixed(4)}) translate(-540,-1500)">${s.draw(lt, t, s.at, dur)}</g></g>`;
    if (s.tag) svg += L.ageTag(s.tag, lt);
    if (s.banner) svg += L.banner(s.banner[0], s.banner[1], lt);
    if (!s.noSubs) svg += L.subtitles(SUBS, CHUNKS, t, s.subY || 640);
    // transición de nubes
    for (const n of SC) if (n.trans === 'clouds' && Math.abs(t - n.start) < 0.5) svg += L.clouds((t - n.start + 0.5) / 1.0);
    document.getElementById('stage').innerHTML = svg;
  };
})();
