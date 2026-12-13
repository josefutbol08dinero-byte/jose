# Une los anchors.json (por cuadro) de cada toma en un solo JSON para Remotion
import json, os, sys
root, out = sys.argv[1], sys.argv[2]
d = {}
for sh in sorted(os.listdir(root)):
    p = os.path.join(root, sh, 'anchors.json')
    if os.path.exists(p):
        d[sh] = json.load(open(p))
json.dump(d, open(out, 'w'))
print(list(d))
