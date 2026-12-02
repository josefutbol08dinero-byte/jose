c=open('cooper.html').read() if False else open('/home/user/jose/video/cooper.html').read()
a=c.index("import * as THREE from 'three';");b=c.index("const stages=[];")
core=c[a:b]
old="const TL = await (await fetch('cooper/build/timeline.json')).json();"
assert old in core
core=core.replace(old,"const TL=await (await fetch('proyectos/'+new URLSearchParams(location.search).get('proj')+'/timeline.json')).json();let SOFT=TL.style==='explain';")
t="const toonMat=c=>new THREE.MeshToonMaterial({color:c,gradientMap:grad});";assert t in core
core=core.replace(t,"const toonMat=c=>SOFT?new THREE.MeshStandardMaterial({color:c,roughness:0.9,metalness:0,flatShading:true}):new THREE.MeshToonMaterial({color:c,gradientMap:grad});")
o="if(o.out!==0){const ou=new THREE.Mesh(geo,outMat);ou.scale.set(...k);m.add(ou);}";assert o in core
core=core.replace(o,"if(o.out!==0&&!SOFT){const ou=new THREE.Mesh(geo,outMat);ou.scale.set(...k);m.add(ou);}")
fx=open('film/fxlib.js').read()
tm="new THREE.MeshToonMaterial({color:vcol?'#ffffff':color,vertexColors:!!vcol,gradientMap:grad})";assert tm in fx
fx=fx.replace(tm,"(SOFT?new THREE.MeshStandardMaterial({color:vcol?'#ffffff':color,vertexColors:!!vcol,roughness:1,flatShading:true}):new THREE.MeshToonMaterial({color:vcol?'#ffffff':color,vertexColors:!!vcol,gradientMap:grad}))")
core=core.replace('renderer.setSize(W,H,false);','renderer.setSize(Math.round(W*RS),Math.round(H*RS),false);')
core=core.replace("import * as THREE from 'three';","import * as THREE from 'three';\nconst RS=+(new URLSearchParams(location.search).get('rs')||1);")
parts=[open('film/head.html').read(),core,fx,open('film/props.js').read(),open('film/envs.js').read(),open('film/explain.js').read(),open('film/sci.js').read(),open('film/derm.js').read(),open('film/hipo.js').read(),open('film/puppet.js').read(),open('film/director.js').read(),"</script></body></html>"]
open('film.html','w').write("\n".join(parts))
print("film.html",len(open('film.html').read()))
