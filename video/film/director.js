// =============== POST-PROCESADO ===============
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';
const QS=new URLSearchParams(location.search);const PROJ=QS.get('proj');const POST=QS.get('post')!=='0';const DOF=QS.get('dof')!=='0';
const rt=new THREE.WebGLRenderTarget(Math.round(W*RS),Math.round(H*RS),{type:THREE.HalfFloatType,samples:4});
const composer=new EffectComposer(renderer,rt);composer.setPixelRatio(1);composer.setSize(Math.round(W*RS),Math.round(H*RS));
composer.addPass(new RenderPass(scene,cam));
const bloom=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),0.3,0.6,0.9);composer.addPass(bloom);
const bokeh=new BokehPass(scene,cam,{focus:20,aperture:0.00006,maxblur:0.006});if(DOF&&!SOFT)composer.addPass(bokeh);
composer.addPass(new OutputPass());

// =============== ACCIONES ===============
const ACT={
 idle:(a,lt,k)=>({walk:0,mouth:0.1,look:Math.sin(lt*0.7+k)*0.25}),
 talk:(a,lt,k)=>({walk:0,mouth:0.4+0.5*Math.abs(Math.sin(lt*11)),armRx:-0.4+Math.sin(lt*3)*0.3,look:Math.sin(lt*0.9)*0.2}),
 walk:(a,lt,k)=>({walk:1,phase:lt*6+k,armLx:0.1,armRx:0.1}),
 run:(a,lt,k)=>({walk:1.3,phase:lt*11+k,lean:0.2,armLx:0.2,armRx:0.2,mouth:0.3,brow:-0.1}),
 panic:(a,lt,k)=>({walk:0,armLx:-2.6+Math.sin(lt*14+k)*0.4,armRx:-2.6+Math.cos(lt*14+k)*0.4,mouth:1,brow:-0.35,hop:Math.abs(Math.sin(lt*8+k))*0.25,tilt:Math.sin(lt*9+k)*0.06}),
 celebrate:(a,lt,k)=>({walk:0,armLx:-2.7+Math.sin(lt*10+k)*0.3,armRx:-2.7+Math.cos(lt*10+k)*0.3,mouth:1,brow:-0.15,hop:Math.abs(Math.sin(lt*7+k))*0.45}),
 point:(a,lt,k)=>({walk:0,armRx:-1.5,armLx:0.1,look:0.2,brow:-0.1,mouth:0.3}),
 wave:(a,lt,k)=>({walk:0,armRx:-2.5+Math.sin(lt*8)*0.4,armLx:0.1,mouth:0.5}),
 shiver:(a,lt,k)=>({walk:0,tilt:Math.sin(lt*40)*0.03,armLx:-0.8,armRx:-0.8,brow:0.3,mouth:0.2}),
 shock:(a,lt,k)=>({walk:0,armLx:-1.2,armRx:-1.2,mouth:1,brow:-0.4,hop:lt<0.3?lt*1.2:0}),
 think:(a,lt,k)=>({walk:0,armRx:-1.8,armLx:0.1,brow:0.2,look:0.3,nod:0.1}),
 dig:(a,lt,k)=>({walk:0,armRx:-0.9+Math.sin(lt*7)*0.7,armLx:-0.9-Math.sin(lt*7)*0.6,lean:0.25}),
 push:(a,lt,k)=>({walk:0.6,phase:lt*5,armRx:-1.4,armLx:-1.4,lean:0.3,mouth:0.4,brow:-0.2}),
 sad:(a,lt,k)=>({walk:0,brow:0.5,nod:0.25,lean:0.12,armLx:0.2,armRx:0.2,mouth:0}),
 sit:(a,lt,k)=>({walk:0,mouth:0.1,look:Math.sin(lt*0.7+k)*0.3}),
 cheer:(a,lt,k)=>({walk:0,armLx:-2.4,armRx:-2.4,mouth:1,hop:Math.abs(Math.sin(lt*9+k))*0.3}),
 fall:(a,lt,k)=>({walk:0,armLx:-2.4+Math.sin(lt*9)*0.5,armRx:-2.4+Math.cos(lt*9)*0.5,mouth:1,brow:-0.3}),
 salute:(a,lt,k)=>({walk:0,armRx:-2.2,armLx:0.1,brow:-0.1}),
 hold:(a,lt,k)=>({walk:0,armRx:-1.0,armLx:-1.0,mouth:0.2,look:0.2}),
};
// =============== PARTÍCULAS / FX ===============
const FX={};
function inst(g,geo,mat,n){const m=new THREE.InstancedMesh(geo,mat,n);m.frustumCulled=false;g.add(m);return m}
FX.rain=(g,F,o)=>{const n=1500;const m=inst(g,new THREE.BoxGeometry(0.06,1.8,0.06),new THREE.MeshBasicMaterial({color:'#cfe3f5',transparent:true,opacity:0.6}),n);const d=new THREE.Object3D();
 return (lt,t)=>{for(let i=0;i<n;i++){const yy=((40-(t*60+rnd(i)*120)%40)+40)%40;d.position.set(F[0]-30+rnd(i*3)*60+yy*0.1,yy,F[2]-40+rnd(i*5)*44);d.rotation.z=0.2;d.updateMatrix();m.setMatrixAt(i,d.matrix)}m.instanceMatrix.needsUpdate=true}};
FX.snow=(g,F,o)=>{const n=700;const m=inst(g,S(0.09,5,4),new THREE.MeshBasicMaterial({color:'#fff'}),n);const d=new THREE.Object3D();return (lt,t)=>{for(let i=0;i<n;i++){const yy=((30-(t*3+rnd(i)*30)%30)+30)%30;d.position.set(F[0]-25+rnd(i*3)*50+Math.sin(t+i)*1.2,yy,F[2]-35+rnd(i*5)*40);d.updateMatrix();m.setMatrixAt(i,d.matrix)}m.instanceMatrix.needsUpdate=true}};
FX.embers=(g,F,o)=>{const n=260;const m=inst(g,S(0.14,5,4),new THREE.MeshBasicMaterial({color:'#ff9a2a'}),n);const d=new THREE.Object3D();return (lt,t)=>{for(let i=0;i<n;i++){const u=(t*0.25*(0.5+rnd(i))+rnd(i*7))%1;d.position.set(F[0]-30+rnd(i*3)*60+Math.sin(t*0.7+i)*3,u*34,F[2]-40+rnd(i*5)*40);d.scale.setScalar(1-u*0.6);d.updateMatrix();m.setMatrixAt(i,d.matrix)}m.instanceMatrix.needsUpdate=true}};
FX.ash=(g,F,o)=>{const n=500;const m=inst(g,S(0.1,5,4),new THREE.MeshBasicMaterial({color:'#8a8480'}),n);const d=new THREE.Object3D();return (lt,t)=>{for(let i=0;i<n;i++){const yy=((30-(t*4+rnd(i)*30)%30)+30)%30;d.position.set(F[0]-25+rnd(i*3)*50+Math.sin(t*0.8+i)*2,yy,F[2]-40+rnd(i*5)*42);d.updateMatrix();m.setMatrixAt(i,d.matrix)}m.instanceMatrix.needsUpdate=true}};
FX.dust=(g,F,o)=>{const n=90;const arr=[];for(let i=0;i<n;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:fogTex,color:o.col||'#d8c49a',transparent:true,depthWrite:false,opacity:0.25}));s.scale.set(3+rnd(i)*4,2+rnd(i*3)*2,1);g.add(s);arr.push(s)}
 return (lt,t)=>{arr.forEach((s,i)=>s.position.set(F[0]-35+((rnd(i)*70+t*(6+rnd(i*3)*4))%70),0.8+rnd(i*5)*5,F[2]-45+rnd(i*7)*42))}};
FX.confetti=(g,F,o)=>{const n=260;const m=inst(g,new THREE.BoxGeometry(0.22,0.04,0.32),new THREE.MeshBasicMaterial({color:'#fff'}),n);m.instanceColor=new THREE.InstancedBufferAttribute(new Float32Array(n*3),3);for(let i=0;i<n;i++){const c=new THREE.Color().setHSL(rnd(i),0.9,0.55);m.instanceColor.setXYZ(i,c.r,c.g,c.b)}const d=new THREE.Object3D();
 return (lt,t)=>{for(let i=0;i<n;i++){const u=(t*0.5*(0.6+rnd(i))+rnd(i*3))%1;d.position.set(F[0]-14+rnd(i*5)*28,16-u*16,F[2]-12+rnd(i*7)*24);d.rotation.set(t*5+i,t*3,i);d.updateMatrix();m.setMatrixAt(i,d.matrix)}m.instanceMatrix.needsUpdate=true;m.instanceColor.needsUpdate=true}};
FX.sparks=(g,F,o)=>{const n=120;const m=inst(g,S(0.07,4,3),new THREE.MeshBasicMaterial({color:'#ffe680'}),n);const d=new THREE.Object3D();return (lt,t)=>{for(let i=0;i<n;i++){const u=(t*1.2*(0.5+rnd(i))+rnd(i*7))%1;const a=rnd(i)*6.28;d.position.set(F[0]+Math.cos(a)*u*7,F[1]+4+Math.sin(u*3)*2-u*3,F[2]+Math.sin(a)*u*7);d.scale.setScalar(1-u);d.updateMatrix();m.setMatrixAt(i,d.matrix)}m.instanceMatrix.needsUpdate=true}};
FX.fog=(g,F,o)=>{const ms=mist(o.col||'#d8e4f0',16,1.5,o.op||0.16);ms.forEach(m=>g.add(m));return (lt,t)=>{ms.forEach(m=>m.position.set(F[0]-70+((m.userData.i*11+t*1.3)%140),m.userData.y,F[2]-10-m.userData.i*4))}};
FX.birds=(g,F,o)=>{const arr=[0,1,2,3,4,5].map(k=>{const b=new THREE.Group();const w1=box(1.1,0.05,0.3,'#222',{out:0,cast:false}),w2=box(1.1,0.05,0.3,'#222',{out:0,cast:false});w1.position.x=-0.55;w2.position.x=0.55;b.add(w1,w2);b.userData={w1,w2};g.add(b);return b});
 return (lt,t)=>{arr.forEach((b,k)=>{b.position.set(F[0]-35+((t*5+k*11)%70),F[1]+12+Math.sin(t*1.3+k)*2+k*1.3,F[2]-30-k*3);const f=Math.sin(t*10+k)*0.6;b.userData.w1.rotation.z=f;b.userData.w2.rotation.z=-f})}};
FX.stars_twinkle=()=>null;FX.lightning=()=>null;
// =============== CONSTRUCCIÓN DE ESCENAS ===============
const SC=[];
TL.scenes.forEach((sc,i)=>{const g=new THREE.Group();g.position.x=i*800;scene.add(g);g.visible=false;const L=LOOKS[sc.look||'day'];const ups=[];
 const F=sc.focus||[0,2.5,0];
 if(sc.env){const u=ENV[sc.env](g,L,sc.eo||{});if(u)ups.push(u)}
 (sc.props||[]).forEach(pp=>{const ob=P[pp.k](pp.o||{});ob.position.set(...(pp.p||[0,0,0]));ob.rotation.y=pp.r||0;if(pp.s)ob.scale.multiplyScalar(pp.s);g.add(ob);if(ob.userData&&ob.userData.upd)ups.push(ob.userData.upd);if(pp.id)ob.userData.id=pp.id});
 const acts=(sc.actors||[]).map((ac,k)=>{const a=actor(ac.k,ac.o||{});a.g.position.set(ac.p[0],ac.y||0,ac.p[1]);a.g.rotation.y=ac.r||0;if(ac.s)a.g.scale.setScalar(ac.s);g.add(a.g);return {a,ac,k}});
 const fxs=(sc.fx||[]).map(f=>{const name=typeof f==='string'?f:f.k;const fn=FX[name](g,F,typeof f==='string'?{}:f);return fn}).filter(Boolean);
 let hero=null;if(sc.hero){hero=makeHero(sc.hero);g.add(hero)}
 SC.push({g,sc,L,ups,acts,fxs,hero});});
// =============== CÁMARA ===============
function rig(sc,F,lt,dur){const type=sc.cam||'push',d=sc.d||16,h=sc.h||4,a=sc.a||0;const u=clamp(lt/dur,0,1),e=sm(u);let p,l=F.slice();let f0=(sc.fov||[48,40]);
 switch(type){
  case 'push':p=[F[0]+a*(1-0.4*e),F[1]+h*(1-0.2*e),F[2]+d*(1-0.42*e)];break;
  case 'pull':p=[F[0]+a*(0.6+0.4*e),F[1]+h*(0.8+0.2*e),F[2]+d*(0.55+0.45*e)];break;
  case 'orbit':{const th=(sc.th0??-0.7)+lt*(sc.sp??0.2);p=[F[0]+Math.sin(th)*d,F[1]+h,F[2]+Math.cos(th)*d];break}
  case 'crane_down':p=[F[0]+a,F[1]+lerp(h*3.4,h*0.9,e),F[2]+d*lerp(1.15,0.7,e)];break;
  case 'crane_up':p=[F[0]+a,F[1]+lerp(h*0.6,h*3.2,e),F[2]+d*lerp(0.7,1.2,e)];break;
  case 'low':p=[F[0]+a*(1-0.5*e),0.8+h*0.12,F[2]+d*lerp(0.85,0.5,e)];break;
  case 'truck':{const x=lerp(-d*0.5,d*0.5,e);p=[F[0]+x+a,F[1]+h,F[2]+d];l=[F[0]+x*0.85,F[1],F[2]];break}
  case 'top':p=[F[0],F[1]+d*1.1,F[2]+3+d*0.25*(1-e)];break;
  case 'dolly':p=[F[0]+a,F[1]+h,F[2]+lerp(d*1.3,d*0.55,e)];f0=[lerp(30,60,e),lerp(30,60,e)];break;
  case 'drift':p=[F[0]+lerp(-a,a,e),F[1]+h,F[2]+d];l=[F[0]+lerp(a*0.3,-a*0.3,e),F[1],F[2]];break;
  case 'static':p=[F[0]+a,F[1]+h,F[2]+d];break;
  default:p=[F[0],F[1]+h,F[2]+d];
 }
 return {p,l,f:lerp(f0[0],f0[1],e)}}
// =============== SUBTÍTULOS ===============
const subEl=document.getElementById('sub');const chunks=[];
TL.words.forEach(sc=>{let i=0;while(i<sc.length){let n=3;const rest=sc.length-i;if(rest===4)n=2;else if(rest===5)n=3;else if(rest<=3)n=rest;
 let grp=sc.slice(i,i+n);const cut=grp.findIndex((w,k)=>k<grp.length-1&&/[.:?!]$/.test(w[0]));if(cut>=0){grp=grp.slice(0,cut+1)}
 while(grp.length>1&&grp.map(w=>w[0]).join(' ').length>20)grp.pop();
 chunks.push({t0:grp[0][1],t1:grp[grp.length-1][2]+0.2,ws:grp});i+=grp.length}});
for(let i=0;i<chunks.length-1;i++)chunks[i].t1=Math.min(chunks[i].t1,chunks[i+1].t0);
let lastChunk=null;
function drawSub(t){const ch=chunks.find(c=>t>=c.t0&&t<c.t1);if(!ch){subEl.style.opacity=0;lastChunk=null;return}
 if(lastChunk!==ch){subEl.innerHTML=ch.ws.map(w=>`<span class="${w[3]?'k':''}">${w[0]}</span>`).join('');lastChunk=ch}
 subEl.style.opacity=1;const a=clamp((t-ch.t0)/0.1,0,1);const hasK=ch.ws.some(w=>w[3]);subEl.style.transform=`translateY(${(1-a)*14}px) scale(${hasK?1+0.07*Math.sin(a*Math.PI):1})`}
// =============== RENDER ===============
const gradeEl=document.getElementById('grade');const fadeEl=document.getElementById('fade');
const tmpV=new THREE.Vector3();
window.renderAt=(t)=>{
 SPEAK=TL.words.some(r=>r.some(w=>t>=w[1]&&t<=w[2]+0.05));
 let si=0;for(let i=0;i<SC.length;i++){if(t>=SC[i].sc.t0)si=i}
 const S_=SC[si],sc=S_.sc;SC.forEach((s,i)=>s.g.visible=i===si);
 const lt=t-sc.t0,dur=Math.max(0.5,(sc.t1||TL.total)-sc.t0),L=S_.L,px=si*800;
 // look
 scene.background=gradBg(L.top,L.bot);if(L.fog){scene.fog=new THREE.Fog(L.fog,L.fn,L.ff)}else scene.fog=null;
 hemi.color.set(L.hemi[0]);hemi.groundColor.set(L.hemi[1]);hemi.intensity=L.hemi[2];sun.color.set(L.sun[0]);sun.intensity=L.sun[1];
 let flash=0;if(sc.fx&&sc.fx.some(f=>(f.k||f)==='lightning')){flash=(Math.sin(t*17)>0.96||Math.sin(t*7+2)>0.985)?1:0}
 if(flash){hemi.intensity*=2.6;sun.intensity*=2.5;scene.background=gradBg('#cfe0ff','#eaf2ff')}
 bloom.strength=L.bloom+(flash?0.4:0);gradeEl.style.background=`linear-gradient(180deg,${L.grade[0]} 0%,rgba(0,0,0,0) 45%,${L.grade[1]} 100%)`;gradeEl.style.opacity=SOFT?0:0.55;
 // update
 if(SOFT){hemi.intensity*=1.45;sun.intensity*=1.3}
 S_.ups.forEach(u=>u(lt,t));S_.fxs.forEach(u=>u(lt,t));
 const F0=sc.focus||[0,2.5,0];
 // actores
 S_.acts.forEach(({a,ac,k})=>{const act=ac.act||'idle';const p0=ac.p;let x=p0[0],z=p0[1];if(ac.to){const u=sm(lt/dur);x=lerp(p0[0],ac.to[0],u);z=lerp(p0[1],ac.to[1],u);const dx=ac.to[0]-p0[0],dz=ac.to[1]-p0[1];if(Math.hypot(dx,dz)>0.01&&!ac.face)a.g.rotation.y=Math.atan2(dx,dz)}
  a.g.position.x=x;a.g.position.z=z;const pose=(ACT[act]||ACT.idle)(a,lt,k);a.pose(pose);
  if(act==='sit'){a.legL.rotation.x=a.legR.rotation.x=-1.45}
  if(act==='fall'){a.g.rotation.x=0.3+lt*2.2;a.g.position.y=(ac.y||0)+(ac.y0||0)*(1-clamp(lt/dur,0,1))}
  else a.g.position.y=(ac.y||0);
  if(ac.bob)a.g.position.y+=Math.sin(t*0.9+k)*ac.bob;});
 ALLBEANS.forEach((b,k)=>{const ph=(t*0.31+k*0.173)%1;const bl=ph<0.045?1-Math.abs(ph-0.0225)/0.0225:0;b.eyeL.scale.y=b.eyeR.scale.y=1-0.92*bl;b.body.scale.y=1.2*(1+0.018*Math.sin(t*2.2+k));b.eyeL.userData.p.position.x=b.eyeR.userData.p.position.x=Math.sin(t*0.9+k*2)*0.014});
 // foco que sigue al primer actor si follow
 let F=F0.slice();if(sc.follow&&S_.acts[0]){const q=S_.acts[0].a.g.position;F=[q.x,F0[1],q.z]}
 const c=rig(sc,F,lt,dur);
 const punch=lerp(1.32,1,sm(lt/0.3));const sh=0.012;
 cam.position.set(px+c.p[0]+Math.sin(t*9.1)*sh,c.p[1]+Math.cos(t*7.3)*sh,c.p[2]);cam.lookAt(px+c.l[0],c.l[1],c.l[2]);
 const wh=Math.max(0,1-lt/0.32);cam.rotateY((si%2?1:-1)*wh*wh*0.5);cam.rotateZ((si%2?-1:1)*wh*wh*0.05);
 let amp=0;(sc.hit||[]).forEach(ti=>{const a=lt-ti;if(a>=0&&a<0.7)amp+=0.5*Math.exp(-a*8)});if(amp){cam.rotateX(Math.sin(t*61)*0.014*amp);cam.rotateY(Math.cos(t*53)*0.014*amp);cam.position.y+=Math.sin(t*67)*0.09*amp}
 cam.fov=c.f/punch;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 if(S_.hero){const hp=S_.hero,H=sc.hero;const D=9,hh=Math.tan(cam.fov*Math.PI/360)*D,hw=hh*cam.aspect;const fw=new THREE.Vector3(),rt=new THREE.Vector3(),upv=new THREE.Vector3();cam.getWorldDirection(fw);rt.crossVectors(fw,cam.up).normalize();upv.crossVectors(rt,fw).normalize();const s=(H.hs||0.15)*hh;const side=H.side||-1;const enter=sm(clamp(lt/0.35,0,1));hp.scale.setScalar(s);hp.position.copy(cam.position).addScaledVector(fw,D).addScaledVector(rt,side*hw*(H.x||0.40)).addScaledVector(upv,-hh*(1.2-0.5*enter)-1.95*s);hp.position.sub(S_.g.position);hp.rotation.y=Math.atan2(-fw.x,-fw.z)-side*0.3;hp.userData.upd(lt,t)}
 // luz
 sun.position.set(px+F[0]+L.sun[2][0],L.sun[2][1],F[2]+L.sun[2][2]);sun.target.position.set(px+F[0],0,F[2]);sun.target.updateMatrixWorld();
 {const d=new THREE.Vector3();cam.getWorldDirection(d);const tg=new THREE.Vector3(px+F[0],F[1],F[2]);rim.position.copy(tg).addScaledVector(d,38).add(new THREE.Vector3(10,22,0));rim.target.position.copy(tg);rim.target.updateMatrixWorld();rim.intensity=L.rim}
 sun.shadow.camera.left=sun.shadow.camera.bottom=-38;sun.shadow.camera.right=sun.shadow.camera.top=38;sun.shadow.camera.updateProjectionMatrix();
 // DOF: enfoca al sujeto
 {const fw=new THREE.Vector3(px+F[0],F[1],F[2]);bokeh.uniforms['focus'].value=cam.position.distanceTo(fw)}
 // grano
 {const gc=document.getElementById('grain'),g2=gc.getContext('2d'),im=g2.createImageData(270,480);let q=(Math.floor(t*48)*2654435761)>>>0;for(let i=0;i<im.data.length;i+=4){q=(q*1664525+1013904223)>>>0;const v=q>>>24;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}g2.putImageData(im,0,0)}
 fadeEl.style.opacity=clamp((t-(TL.total-0.9))/0.8,0,1);
 if(POST)composer.render();else renderer.render(scene,cam);
 if(SOFT){drawSubTop(t);drawOverlays(t,sc);subEl.style.opacity=0}else drawSub(t);return si};
window.ready=true;
