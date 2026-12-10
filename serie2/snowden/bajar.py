import commons, os, time, json
cred = json.load(open('creditos.json')) if os.path.exists('creditos.json') else {}
for l in open('lista.txt'):
    i, t = l.strip().split('|', 1); out = f'fotos/f{i}.jpg'
    if i in cred and os.path.exists(out) and open(out, 'rb').read(2) == b'\xff\xd8': continue
    try: c, lic, art = commons.fetch(t, out)
    except Exception as e: print(i, 'ERR', e, flush=True); continue
    cred[i] = {'file': t, 'lic': lic, 'autor': art[:80]}
    json.dump(cred, open('creditos.json', 'w'), ensure_ascii=False, indent=1)
    print(i, c, lic, art[:50], flush=True); time.sleep(3)
print('DONE')
