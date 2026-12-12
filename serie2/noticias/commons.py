"""Busca/descarga fotos reales con licencia libre de Wikimedia Commons (miniatura estándar 1280 px) y guarda autor+licencia."""
import json, subprocess, sys, urllib.parse, time, hashlib, os
UA = 'CurioShockVideoTool/1.0 (educational short videos) curl'
API = 'https://commons.wikimedia.org/w/api.php?'
def get(url, out=None):
    a = ['curl', '-s', '-m', '60', '-A', UA, url] + (['-o', out, '-w', '%{http_code}'] if out else [])
    for k in range(6):
        r = subprocess.run(a, capture_output=True, text=True).stdout
        if out or r.startswith('{'): return r
        time.sleep(5 * (k + 1))
    return r
def search(q, n=8):
    d = json.loads(get(API + urllib.parse.urlencode({'action': 'query', 'generator': 'search', 'gsrsearch': q + ' filetype:bitmap', 'gsrnamespace': 6, 'gsrlimit': n,
        'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata', 'format': 'json'})))
    res = []
    for p in sorted(d.get('query', {}).get('pages', {}).values(), key=lambda p: p['index']):
        ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
        lic = m.get('LicenseShortName', {}).get('value', '?')
        res.append((p['title'], ii['width'], ii['height'], lic))
    return res
def info(title):
    d = json.loads(get(API + urllib.parse.urlencode({'action': 'query', 'titles': title, 'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata', 'format': 'json'})))
    p = list(d['query']['pages'].values())[0]; ii = p['imageinfo'][0]; m = ii['extmetadata']
    import re
    art = re.sub('<[^>]+>', '', m.get('Artist', {}).get('value', '')).strip()
    return ii['url'], ii['width'], m.get('LicenseShortName', {}).get('value', ''), art
def fetch(title, out):
    url, w, lic, art = info(title); url = url.split('?')[0]
    name = url.split('/')[-1]; pre = url.split('/commons/')[0] + '/commons/thumb/' + url.split('/commons/')[1]
    tw = 960 if w > 960 else None
    u = f'{pre}/{tw}px-{name}' if tw else url
    if name.lower().endswith(('.tif', '.tiff')): u = f'{pre}/lossy-page1-{tw or 960}px-{name}.jpg'
    for k in range(4):
        c = get(u, out)
        if c == '200': break
        time.sleep(8 * (k + 1))
    return c, lic, art
if __name__ == '__main__':
    if sys.argv[1] == 's' and False:
        for r in search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 8): print(r)

def search_kind(q, kind='bitmap', n=8):
    d = json.loads(get(API + urllib.parse.urlencode({'action': 'query', 'generator': 'search', 'gsrsearch': q + f' filetype:{kind}', 'gsrnamespace': 6, 'gsrlimit': n,
        'prop': 'imageinfo', 'iiprop': 'url|size|extmetadata|mediatype', 'format': 'json'})))
    res = []
    for p in sorted(d.get('query', {}).get('pages', {}).values(), key=lambda p: p['index']):
        ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
        res.append((p['title'], ii.get('width'), ii.get('height'), round(float(m.get('Duration', {}).get('value', 0) or 0)), m.get('LicenseShortName', {}).get('value', '?')))
    return res
def fetch_video(title, out):
    """Descarga un vídeo de Commons (transcodificación 720p/480p) y devuelve (código, licencia, autor)."""
    url, w, lic, art = info(title); url = url.split('?')[0]
    name = url.split('/')[-1]; tail = url.split('/commons/')[1]
    base = url.split('/commons/')[0] + '/commons/transcoded/' + tail + '/' + name
    for suf in ('.720p.vp9.webm', '.480p.vp9.webm', '.720p.webm', '.480p.webm', '.360p.vp9.webm', ''):
        u = base + suf if suf else url
        for k in range(3):
            c = get(u, out)
            if c == '200': return c, lic, art
            if c in ('404', '400', '403'): break
            time.sleep(10 * (k + 1))
    return c, lic, art
if __name__ == '__main__' and sys.argv[1] in ('v', 'b'):
    for r in search_kind(sys.argv[2], 'video' if sys.argv[1] == 'v' else 'bitmap', int(sys.argv[3]) if len(sys.argv) > 3 else 8): print(r)

def fetch_clip(title, ss, dur, out):
    """Baja SOLO un trozo de un vídeo de Commons (ffmpeg con rangos HTTP a través del proxy)."""
    import os
    url, w, lic, art = info(title); url = url.split('?')[0]
    name = url.split('/')[-1]; tail = url.split('/commons/')[1]
    base = url.split('/commons/')[0] + '/commons/transcoded/' + tail + '/' + name
    cands = [base + s for s in ('.720p.vp9.webm', '.480p.vp9.webm', '.720p.webm', '.480p.webm')] + [url]
    for u in cands:
        for k in range(4):
            r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-http_proxy', os.environ.get('HTTPS_PROXY', ''), '-ca_file', '/root/.ccr/ca-bundle.crt',
                                '-user_agent', UA, '-ss', str(ss), '-i', u, '-t', str(dur), '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out],
                               capture_output=True, text=True)
            if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 20000: return '200', lic, art
            if '404' in r.stderr or 'Not Found' in r.stderr: break
            time.sleep(12 * (k + 1))
    return 'fail', lic, art
