import re
c=open('cooper.html').read()
a=c.index("import * as THREE from 'three';")
b=c.index("const stages=[];")
core=c[a:b]
core=core.replace("const TL = await (await fetch('cooper/build/timeline.json')).json();","")
# quita el bloque de render específico antiguo no incluido; conserva helpers
parts=[open('film/head.html').read(),core,open('film/fxlib.js').read(),open('film/props.js').read(),open('film/envs.js').read(),open('film/director.js').read(),"</script></body></html>"]
open('film.html','w').write("\n".join(parts))
print("film.html",len(open('film.html').read()))
