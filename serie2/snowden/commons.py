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
    if sys.argv[1] == 's':
        for r in search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 8): print(r)
