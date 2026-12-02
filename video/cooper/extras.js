
// ---------- mejoras visuales por escena ----------
const glowTex=tex((c,w,h)=>{const g=c.createRadialGradient(w/2,h/2,0,w/2,h/2,w/2);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(0.25,'rgba(255,255,255,0.55)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,w,h)},128,128);
const glow=(col,size,op=1)=>{const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex,color:col,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,opacity:op,fog:false}));sp.scale.set(size,size,1);return sp};
const fogTex=tex((c,w,h)=>{const g=c.createRadialGradient(w/2,h/2,0,w/2,h/2,w/2);g.addColorStop(0,'rgba(255,255,255,0.5)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,w,h)},128,128);
const mist=(col,n,y,op)=>{const arr=[];for(let i=0;i<n;i++){const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:fogTex,color:col,transparent:true,depthWrite:false,opacity:op}));sp.scale.set(14+rnd(i)*10,5+rnd(i*3)*3,1);sp.userData={i,y:y+rnd(i*5)*2};arr.push(sp)}return arr};
const fx={};
function seatedPassengers(g,skip){const arr=[];let k=0;for(let r=0;r<10;r++)for(const sx of[-1,1])for(const oo of[0,1]){const x=sx*(2.0+oo*1.25),z=-30+r*4;if(skip&&Math.abs(x-skip[0])<0.5&&Math.abs(z-skip[1])<1.5)continue;if(rnd(r*7+oo*3+(sx+1))<0.45)continue;
  const p=person({shirt:['#8a4f9e','#3a9a5a','#d9822b','#c0392b','#3a7ca5','#6b4a9a','#e0b030'][k%7],skin:['#e8b88a','#d9a678','#f1c9a0','#b98462'][k%4],hat:k%5==0?'straw':undefined});p.g.position.set(x,0.5,z+0.1);p.g.rotation.y=0;g.add(p.g);arr.push({p,k});k++}return arr}
function cabinDetails(g){for(const sx of[-1,1]){for(let r=0;r<12;r++){const bin=box(1.6,0.9,3.2,'#e7e2d6',{out:0.03,cast:false});bin.position.set(sx*3.35,5.3,-32+r*4);g.add(bin);const lt_=glow('#fff4d0',1.4,0.5);lt_.position.set(sx*2.2,5.9,-32+r*4);g.add(lt_)}}
 for(let r=0;r<12;r++)for(const sx of[-1,1])for(const oo of[0,1]){const hc=box(0.9,0.5,0.1,'#f5f5f5',{out:0,cast:false});hc.position.set(sx*(2.0+oo*1.25),2.0,-30+r*4-0.7);g.add(hc)}}
for(const i of[2,4]){const g=st[i].g;cabinDetails(g);const pax=seatedPassengers(g,[-3.2,-4]);
 fx[i]=(lt)=>{pax.forEach(({p,k})=>{const react=i==2&&lt>3.0?1:0;p.pose({walk:0,mouth:react?0.8:0.1,brow:react?-0.3:0.1,look:Math.sin(lt*0.6+k)*0.5*(react?2:1),hop:react?Math.abs(Math.sin(lt*8+k))*0.12:0,armLx:react?-1.6:0.05,armRx:react?-1.6:0.05});p.legL.rotation.x=p.legR.rotation.x=-1.45;p.root.position.y+=0})}}
{const g=st[1].g;for(let k=0;k<3;k++){const b=box(5,0.5,1.2,'#7b8aa6');b.position.set(-12,0.5,3+k*3.2);g.add(b)}
 for(let k=0;k<6;k++){const pnl=box(3,0.1,1.2,'#ffffff',{out:0,cast:false});pnl.position.set(-8+k*4,9.6,-2);g.add(pnl);const gl=glow('#fff6dd',5,0.45);gl.position.set(-8+k*4,9,-2);g.add(gl)}
 const walkers=[0,1,2,3,4].map(k=>{const p=person({shirt:['#c0392b','#3a7ca5','#e0b030','#6b4a9a','#3a9a5a'][k],skin:['#e8b88a','#d9a678','#b98462'][k%3],hat:k==2?'cap':undefined,capc:'#555'});g.add(p.g);return p});
 for(let k=0;k<4;k++){const lg=box(1.0,1.4,0.5,['#7a2f2f','#2f5a7a','#4a4a4a','#6a5a2a'][k]);lg.position.set(7+k*1.4,0.7,2+(k%2)*1.5);g.add(lg)}
 fx[1]=(lt)=>{walkers.forEach((p,k)=>{const dir=k%2?1:-1;const x=((lt*1.6*dir+k*9)%34+34)%34-17;p.g.position.set(x,0,5.5+k*0.9);p.g.rotation.y=dir>0?Math.PI/2:-Math.PI/2;p.pose({walk:1,phase:lt*6+k*2,armLx:0.2,armRx:0.2,lean:0.05})})}}
{const g=st[0].g;const ms=mist('#9fb0d6',16,1.2,0.16);ms.forEach(m=>g.add(m));
 for(let i=0;i<30;i++){const gl=glow('#ffcf70',2.2,0.85);gl.position.set(-6+(i%2)*12,0.5,-60+Math.floor(i/2)*7);g.add(gl)}
 const mg=glow('#fff6c8',60,0.35);mg.position.set(40,60,-199);g.add(mg);
 const beams=[0,1].map(k=>{const m=new THREE.Mesh(new THREE.ConeGeometry(5,120,16,1,true),new THREE.MeshBasicMaterial({color:'#bcd0ff',transparent:true,opacity:0.07,side:THREE.DoubleSide,depthWrite:false,fog:false}));m.position.set(-30+k*60,45,-90);g.add(m);return m});
 fx[0]=(lt)=>{ms.forEach(m=>{m.position.set(((m.userData.i*9+lt*1.4)%90)-45,m.userData.y,-5-m.userData.i*4)});beams.forEach((b,k)=>{b.rotation.z=Math.sin(lt*0.5+k*2)*0.6;b.rotation.x=Math.cos(lt*0.4+k)*0.25})}}
{const g=st[3].g;const gl=glow('#9dffb8',9,0.35);gl.position.set(1.2,2.4,-0.4);g.add(gl);const dm=new THREE.InstancedMesh(S(0.04,5,4),new THREE.MeshBasicMaterial({color:'#ffffff'}),60);g.add(dm);const o=new THREE.Object3D();
 fx[3]=(lt)=>{gl.material.opacity=0.2+0.2*Math.sin(lt*3)+(lt>2?0.25:0);for(let i=0;i<60;i++){o.position.set(-9+rnd(i)*18+Math.sin(lt*0.5+i)*0.5,((rnd(i*3)*8+lt*0.35)%8),-3+rnd(i*5)*8);o.updateMatrix();dm.setMatrixAt(i,o.matrix)}dm.instanceMatrix.needsUpdate=true}}
{const g=st[5].g;const sk=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshToonMaterial({color:'#2b2f45',gradientMap:grad}),40);const o=new THREE.Object3D();
 for(let i=0;i<40;i++){const h=6+rnd(i)*26;o.position.set(-70+i*3.6,h/2,-80-rnd(i*3)*10);o.scale.set(3+rnd(i*5)*2,h,3);o.updateMatrix();sk.setMatrixAt(i,o.matrix)}g.add(sk);
 const win=new THREE.InstancedMesh(new THREE.BoxGeometry(0.4,0.5,0.1),new THREE.MeshBasicMaterial({color:'#ffd77a'}),260);for(let i=0;i<260;i++){const b=Math.floor(rnd(i)*40);const h=6+rnd(b)*26;o.position.set(-70+b*3.6+(rnd(i*3)-.5)*3,1+rnd(i*5)*(h-2),-78.4-rnd(b*3)*10);o.scale.setScalar(1);o.updateMatrix();win.setMatrixAt(i,o.matrix)}g.add(win);
 const tw=box(2.4,22,2.4,'#3a3f58');tw.position.set(-30,11,-60);g.add(tw);const cab=box(6,3,6,'#6aa0cc');cab.position.set(-30,23,-60);g.add(cab);const bc=glow('#ff4040',5,1);bc.position.set(-30,25.5,-60);g.add(bc);
 const lg=glow('#ffb070',70,0.5);lg.position.set(0,6,-130);g.add(lg);
 fx[5]=(lt)=>{bc.material.opacity=Math.floor(lt*2)%2?1:0.1}}
{const g=st[6].g;for(const sx of[-2.35,2.35,0]){const c=box(0.18,0.18,70,'#ffffff',{out:0,cast:false});c.material=new THREE.MeshBasicMaterial({color:'#dfe9ff',transparent:true,opacity:0.35});c.position.set(sx,sx==0?2.4:1.1,-50);g.add(c)}
 const mg=glow('#cfe0ff',70,0.45);mg.position.set(-80,70,-199);g.add(mg);
 const sh=glow('#ffffff',3,1);g.add(sh);
 for(let k=0;k<12;k++){const c=cloud(0,0,0,2.5+rnd(k)*2);c.children.forEach(m=>m.material.color.set('#26324f'));c.position.set(-80+rnd(k*3)*160,-18-rnd(k)*10,-120+rnd(k*5)*60);g.add(c)}
 fx[6]=(lt)=>{const u=clamp((lt-1.0)/0.5,0,1);sh.visible=lt>1&&lt<1.5;sh.position.set(lerp(60,-40,u),lerp(60,30,u),-120)}}
{const g=st[8].g;const wt=tex((c,w,h)=>{c.clearRect(0,0,w,h);c.strokeStyle='rgba(255,255,255,0.55)';c.lineWidth=5;for(let i=0;i<22;i++){const y=rnd(i)*h,x=rnd(i*3)*w;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+40,y-12,x+90,y);c.stroke()}},512,256);wt.wrapS=wt.wrapT=THREE.RepeatWrapping;wt.repeat.set(5,2);
 const wm=new THREE.Mesh(new THREE.PlaneGeometry(60,16),new THREE.MeshBasicMaterial({map:wt,transparent:true}));wm.rotation.x=-Math.PI/2;wm.position.set(0,0.13,-12);g.add(wm);
 const rays=new THREE.Mesh(new THREE.ConeGeometry(14,90,20,1,true),new THREE.MeshBasicMaterial({color:'#fff3c0',transparent:true,opacity:0.1,side:THREE.DoubleSide,depthWrite:false,fog:false}));rays.position.set(10,30,-100);rays.rotation.z=0.25;g.add(rays);
 const birds=[0,1,2,3,4].map(k=>{const b=new THREE.Group();const w1=box(0.9,0.05,0.25,'#222',{out:0,cast:false}),w2=box(0.9,0.05,0.25,'#222',{out:0,cast:false});w1.position.x=-0.45;w2.position.x=0.45;b.add(w1,w2);b.userData={w1,w2};g.add(b);return b});
 const reeds=new THREE.InstancedMesh(new THREE.BoxGeometry(0.06,1.4,0.06),new THREE.MeshToonMaterial({color:'#6b8a2e',gradientMap:grad}),200);const o=new THREE.Object3D();for(let i=0;i<200;i++){o.position.set(-25+rnd(i)*50,0.7,-5-rnd(i*3)*2.5);o.rotation.z=(rnd(i*5)-.5)*0.3;o.scale.y=0.7+rnd(i*7)*0.8;o.updateMatrix();reeds.setMatrixAt(i,o.matrix)}g.add(reeds);
 fx[8]=(lt)=>{wt.offset.x=-lt*0.05;wt.offset.y=lt*0.02;birds.forEach((b,k)=>{b.position.set(-30+((lt*5+k*9)%60),14+Math.sin(lt*1.5+k)*2+k*1.2,-30-k*3);const f=Math.sin(lt*10+k)*0.6;b.userData.w1.rotation.z=f;b.userData.w2.rotation.z=-f})}}
{const g=st[9].g;const ms=mist('#7f93c0',14,1.4,0.14);ms.forEach(m=>g.add(m));const ff=[];for(let i=0;i<40;i++){const gl=glow('#d9ff8a',0.9,0.9);g.add(gl);ff.push(gl)}
 const mg=glow('#cfe0ff',50,0.5);mg.position.set(0,34,-119);g.add(mg);
 fx[9]=(lt)=>{ms.forEach(m=>m.position.set(((m.userData.i*11+lt*1.2)%100)-50,m.userData.y,-14-m.userData.i*2.5));ff.forEach((f,i)=>{f.position.set(-25+rnd(i)*50+Math.sin(lt*0.8+i)*2,1.5+rnd(i*3)*8+Math.sin(lt*1.3+i*2)*1,-5-rnd(i*5)*25);f.material.opacity=0.4+0.5*Math.abs(Math.sin(lt*1.7+i))})}}
Object.keys(fx).forEach(i=>{const orig=st[i].u;st[i].u=(lt,dur)=>{fx[i](lt,dur);return orig(lt,dur)}});
