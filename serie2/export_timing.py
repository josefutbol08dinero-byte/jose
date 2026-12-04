"""Exporta tiempos (inicio de escenas, palabras, subtítulos) para el motor 3D:  cd video && python3 ../export_timing.py"""
import sys, os, json
sys.path[:0] = ['/home/user/jose/serie', '/home/user/jose/tiktok_catedral', '/home/user/jose/tiktok_escobar_ratas', os.getcwd()]
import render_hq as RQ
from render_hq import START, DURS, WORDS, TOTAL, FPS, NFR, CHUNKS2, norm
out = {'fps': FPS, 'total': TOTAL, 'nfr': NFR, 'starts': list(START), 'durs': list(DURS), 'voice_delay': 0.12,
       'words': [[{'w': w['w'], 'n': norm(w['w']), 't': w['t']} for w in ws] for ws in WORDS],
       'chunks': [{'t0': c['t0'], 't1': c['t1'], 'words': [[w, t, 1 if (norm(w) in RQ.KEY or any(ch.isdigit() for ch in w)) else 0] for w, t in c['words']]} for c in CHUNKS2]}
json.dump(out, open('timing3d.json', 'w'), ensure_ascii=False); print('ok', len(out['chunks']), 'subs', round(TOTAL, 1), 's')
