s=open('cooper.html').read()
def rep(a,b,cnt=1):
    global s
    assert a in s,"NOT FOUND: "+a[:70]; s=s.replace(a,b,cnt)
rep("renderer.shadowMap.type=THREE.PCFShadowMap","renderer.shadowMap.type=THREE.PCFSoftShadowMap")
rep("sun.shadow.mapSize.set(2048,2048)","sun.shadow.mapSize.set(4096,4096)")
rep("scene.add(sun,sun.target);","scene.add(sun,sun.target);const rim=new THREE.DirectionalLight(0xa8c8ff,1.3);scene.add(rim,rim.target);")
rep("canvas{display:block;width:1080px;height:1920px}","canvas{display:block;width:1080px;height:1920px;filter:contrast(1.1) saturate(1.22) brightness(1.03)}\n#grain{position:absolute;inset:0;width:1080px;height:1920px;mix-blend-mode:overlay;opacity:.16;pointer-events:none}")
rep('<canvas id="c"></canvas>','<canvas id="c"></canvas><canvas id="grain" width="270" height="480"></canvas>')
rep("rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%","rgba(0,0,0,0) 48%,rgba(0,0,0,.55) 100%")
rep("function bean(o={}){","const ALLBEANS=[];\nfunction bean(o={}){")
rep("const eyeL=M(S(0.045),'#111',{out:0}),eyeR=eyeL.clone();eyeL.position.set(-0.14,0.04,0.36);eyeR.position.set(0.14,0.04,0.36);head.add(eyeL,eyeR);",
 "const mkEye=(x)=>{const e=new THREE.Group();const w=M(S(0.085,12,10),'#fff',{out:0});w.scale.z=0.55;e.add(w);const p=M(S(0.045,8,6),'#111',{out:0});p.position.z=0.04;e.add(p);e.position.set(x,0.04,0.35);head.add(e);e.userData.p=p;return e};const eyeL=mkEye(-0.14),eyeR=mkEye(0.14);")
rep(" api.pose();return api}"," api.pose();ALLBEANS.push(api);return api}")
rep(" const c=st[si].u(lt,dur);const px=X(si);",
""" const c=st[si].u(lt,dur);const px=X(si);
 ALLBEANS.forEach((b,k)=>{const ph=(t*0.31+k*0.173)%1;const bl=ph<0.045?1-Math.abs(ph-0.0225)/0.0225:0;b.eyeL.scale.y=b.eyeR.scale.y=1-0.92*bl;
  b.body.scale.y=1.2*(1+0.018*Math.sin(t*2.2+k));b.eyeL.userData.p.position.x=b.eyeR.userData.p.position.x=Math.sin(t*0.9+k*2)*0.014;});""")
rep("cam.lookAt(px+c.l[0],c.l[1],c.l[2]);cam.fov=c.f/punch;cam.updateProjectionMatrix();",
""" cam.lookAt(px+c.l[0],c.l[1],c.l[2]);
 const wh=Math.max(0,1-lt/0.32);cam.rotateY((si%2?1:-1)*wh*wh*0.5);cam.rotateZ((si%2?-1:1)*wh*wh*0.05);
 let amp=0;IMPACTS.forEach(ti=>{const a=t-ti;if(a>=0&&a<0.7)amp+=0.5*Math.exp(-a*8)});cam.rotateX(Math.sin(t*61)*0.012*amp);cam.rotateY(Math.cos(t*53)*0.012*amp);cam.position.y+=Math.sin(t*67)*0.08*amp;
 cam.fov=c.f/punch;cam.updateProjectionMatrix();
 {const d=new THREE.Vector3();cam.getWorldDirection(d);const tg=new THREE.Vector3(px+c.l[0],c.l[1],c.l[2]);rim.position.copy(tg).addScaledVector(d,38).add(new THREE.Vector3(10,22,0));rim.target.position.copy(tg);rim.target.updateMatrixWorld();rim.intensity=NIGHTISH.has(si)?1.8:0.9}
 {const gc=document.getElementById('grain'),g2=gc.getContext('2d'),im=g2.createImageData(270,480);let q=(Math.floor(t*48)*2654435761)>>>0;for(let i=0;i<im.data.length;i+=4){q=(q*1664525+1013904223)>>>0;const v=q>>>24;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}g2.putImageData(im,0,0)}""")
rep("window.renderAt=(t)=>{","const IMPACTS=[TL.starts[0]+0.9,TL.starts[0]+3.0,TL.starts[2]+3.1,TL.starts[5]+0.4,TL.starts[7]+1.9,TL.starts[9]+0.8,TL.starts[9]+2.7];\nconst NIGHTISH=new Set([0,3,4,6,7,9]);\nwindow.renderAt=(t)=>{")
a=s.index("// ===== 7:");b=s.index("// ===== 8:")
s=s[:a]+open('cooper/stage7.js').read()+s[b:]
j=s.index("// ---------- subtítulos")
s=s[:j]+open('cooper/extras.js').read()+"\n"+s[j:]
open('cooper.html','w').write(s)
print("patched")
