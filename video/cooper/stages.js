// ---------- helpers específicos Cooper ----------
const hatFedora=()=>{const g=new THREE.Group();const br=M(new THREE.CylinderGeometry(0.58,0.58,0.05,20),'#2a2a30',{out:0.05});g.add(br);const cr=M(new THREE.CylinderGeometry(0.33,0.4,0.34,14),'#2a2a30',{out:0.05});cr.position.y=0.18;g.add(cr);const bd=M(new THREE.CylinderGeometry(0.41,0.41,0.08,14),'#a33',{out:0.05});bd.position.y=0.07;g.add(bd);return g};
const hatCap=(c='#1f3f7a')=>{const g=new THREE.Group();const cr=M(new THREE.CylinderGeometry(0.34,0.38,0.22,14),c,{out:0.05});cr.position.y=0.1;g.add(cr);const v=box(0.5,0.04,0.3,c,{out:0.05});v.position.set(0,0.0,0.32);g.add(v);return g};
function person(o){const b=bean(o);if(o.hat==='fedora'||o.hat==='cap'){/* sombrero custom */const h=o.hat==='fedora'?hatFedora():hatCap(o.capc);h.position.set(0,0.36,0);b.head.add(h)}
 if(o.shades){const s=box(0.5,0.1,0.06,'#050505',{out:0});s.position.set(0,0.06,0.37);b.head.add(s)}
 if(o.tie){const t=box(0.14,0.7,0.06,o.tie,{out:0});t.position.set(0,1.75,0.49);b.root.add(t)}return b}
function cooper(){return person({hat:'fedora',shirt:'#15151c',skin:'#e6bd95',shades:true,tie:'#111',shoe:'#111'})}
function plane(){const g=new THREE.Group();const W='#eef0f4',R='#c0262d';
 const fus=M(new THREE.CylinderGeometry(1.7,1.7,22,22),W,{out:0.025});fus.rotation.x=Math.PI/2;g.add(fus);
 const nose=M(S(1.7,18,12),W,{out:0.025});nose.position.z=11;nose.scale.z=1.5;g.add(nose);
 const tailc=M(new THREE.ConeGeometry(1.7,5,18),W,{out:0.025});tailc.rotation.x=-Math.PI/2;tailc.position.z=-13.5;g.add(tailc);
 for(const s of[-1,1]){const st=box(0.06,0.4,20,R,{out:0});st.position.set(s*1.72,-0.1,-0.5);g.add(st);
  const w=box(10,0.2,3.6,'#cfd3da',{out:0.03});w.position.set(s*6.2,-0.6,0.5);w.rotation.y=s*-0.45;g.add(w);
  const stab=box(4.2,0.14,1.6,'#cfd3da',{out:0.03});stab.position.set(s*2.1,5.9,-12.6);stab.rotation.y=s*-0.35;g.add(stab);
  const en=M(new THREE.CylinderGeometry(0.62,0.62,2.8,14),'#9aa0aa');en.rotation.x=Math.PI/2;en.position.set(s*2.35,1.1,-9.4);g.add(en);
  for(let k=0;k<9;k++){const win=box(0.05,0.5,0.45,'#233a55',{out:0});win.position.set(s*1.71,0.7,-6+k*1.7);g.add(win)}}
 const fin=box(0.25,5.2,3.6,R,{out:0.03});fin.position.set(0,3.6,-12);fin.rotation.x=-0.18;g.add(fin);
 const en3=M(new THREE.CylinderGeometry(0.7,0.7,3.2,14),'#9aa0aa');en3.rotation.x=Math.PI/2;en3.position.set(0,2.4,-11.8);g.add(en3);
 const glow=new THREE.Mesh(new THREE.CircleGeometry(0.55,14),new THREE.MeshBasicMaterial({color:'#ffb347'}));glow.position.set(0,2.4,-13.45);glow.rotation.y=Math.PI;g.add(glow);g.userData.glow=glow;
 const stair=pivot(g,0,-1.2,-13);const rp=box(1.6,0.12,4,'#8a8f99',{out:0.04});rp.position.z=-2;stair.add(rp);g.userData.stair=stair;stair.rotation.x=0;return g}
function terminalWall(g,x,z,w,h,color){const b=box(w,h,0.4,color,{out:0,cast:false});b.position.set(x,h/2,z);g.add(b);return b}
function seat(col='#3d5a80'){const g=new THREE.Group();const b=box(1.2,0.5,1.2,col);b.position.y=0.8;g.add(b);const k=box(1.2,1.5,0.28,col);k.position.set(0,1.6,-0.55);g.add(k);const f=box(1.2,0.8,0.8,'#2a2a2a',{out:0});f.position.set(0,0.4,0);g.add(f);return g}
function sprite(w,h,draw,cw=512,ch=256){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:tex(draw,cw,ch),transparent:true,depthWrite:false}));s.scale.set(w,h,1);return s}
function cashBundle(){const g=new THREE.Group();const b=box(0.9,0.28,0.5,'#4fa86a');g.add(b);const bd=box(0.2,0.3,0.52,'#e8e1b6',{out:0});g.add(bd);return g}
function stars(n,r){const geo=new THREE.BufferGeometry();const p=new Float32Array(n*3);for(let i=0;i<n;i++){const a=rnd(i)*6.28,e=0.1+rnd(i*3)*1.2;p[i*3]=Math.cos(a)*r*Math.cos(e);p[i*3+1]=Math.sin(e)*r;p[i*3+2]=Math.sin(a)*r*Math.cos(e)}geo.setAttribute('position',new THREE.BufferAttribute(p,3));return new THREE.Points(geo,new THREE.PointsMaterial({color:'#fff',size:1.6,sizeAttenuation:false,fog:false}))}
function pine(){const g=new THREE.Group();const t=M(new THREE.CylinderGeometry(0.25,0.35,2,6),'#4a3424');t.position.y=1;g.add(t);for(let k=0;k<3;k++){const c=M(new THREE.ConeGeometry(2.1-k*0.5,2.6,8),['#1f4d2e','#256338','#2c7443'][k]);c.position.y=2.6+k*1.5;g.add(c)}return g}
const dark=(c)=>{scene.background=new THREE.Color(c);scene.fog=new THREE.Fog(c,30,170)};

// ---------- etapas ----------
const stages=[];const X=(i)=>i*400;
function stage(i){const g=new THREE.Group();g.position.x=X(i);scene.add(g);return g}
const keyCam=(t,ks)=>{let a=ks[0],b=ks[ks.length-1];for(let i=0;i<ks.length-1;i++){if(t>=ks[i][0]&&t<=ks[i+1][0]){a=ks[i];b=ks[i+1];break}}if(t<=ks[0][0]){b=a}if(t>=ks[ks.length-1][0]){a=b}
 const k=a===b?0:sm((t-a[0])/(b[0]-a[0]));return{p:[0,1,2].map(j=>lerp(a[1][j],b[1][j],k)),l:[0,1,2].map(j=>lerp(a[2][j],b[2][j],k)),f:lerp(a[3]??42,b[3]??42,k)}};
const st=[];const NIGHT='#0f1830';
// ===== 0: gancho — pista de noche =====
{const g=stage(0);g.add(ground('#2b2d36',500,40));const pl=plane();pl.position.set(-18,2.2,-26);pl.rotation.y=Math.PI/2*0.85;g.add(pl);
 g.add(stars(300,300));const moon=sunDisc(g,40,60,-200,9,'#f4f1d0');
 const lights=new THREE.InstancedMesh(S(0.22,6,5),new THREE.MeshBasicMaterial({color:'#ffd77a'}),30);const o=new THREE.Object3D();for(let i=0;i<30;i++){o.position.set(-6+(i%2)*12,0.25,-60+Math.floor(i/2)*7);o.updateMatrix();lights.setMatrixAt(i,o.matrix)}g.add(lights);
 const cp=cooper();g.add(cp.g);const bc=box(0.9,0.65,0.25,'#2b1b10');bc.position.set(0.75,0,0.05);cp.armR.add(bc);bc.position.set(0,-1.0,0.2);
 const spot=new THREE.Mesh(new THREE.ConeGeometry(6,30,24,1,true),new THREE.MeshBasicMaterial({color:'#fff6c8',transparent:true,opacity:0.12,side:THREE.DoubleSide,depthWrite:false}));spot.position.set(0,15,-8);g.add(spot);
 st[0]={g,u(lt){dark(NIGHT);sun.intensity=0.7;hemi.intensity=0.9;sun.color.set('#9fb5ff');
  const z=-40+lt*5.2;cp.g.position.set(0,0,Math.min(z,2));cp.g.rotation.y=0;const ph=lt*5.5;cp.pose({walk:lt<7?1:0,phase:ph,armRx:0,armLx:0.1,brow:0.1,mouth:0});spot.position.z=cp.g.position.z-1;
  return keyCam(lt,[[0,[-8,1.4,12],[0,2.5,-20],60],[3,[3,1.2,10],[0,2.6,-6],46],[7,[0,2.0,12],[0,2.6,0],36]])},light:[20,40,20]}}
// ===== 1: aeropuerto — compra del boleto =====
{const g=stage(1);const fl=box(40,0.3,40,'#bfb8a8',{out:0,cast:false});fl.position.y=-0.15;g.add(fl);
 const back=box(40,16,0.5,'#d7d1c0',{out:0,cast:false});back.position.set(0,8,-9);g.add(back);
 const win=box(18,8,0.3,'#9fd2f2',{out:0.02,cast:false});win.position.set(-3,6,-8.7);g.add(win);const pl=plane();pl.scale.setScalar(0.55);pl.position.set(-3,4.1,-20);pl.rotation.y=Math.PI/2;g.add(pl);
 const asp=box(60,0.2,30,'#555',{out:0,cast:false});asp.position.set(0,-0.05,-26);g.add(asp);
 const cn=box(9,2.2,2.2,'#f0f0f0');cn.position.set(0,1.1,-2);g.add(cn);const top=box(9.2,0.2,2.4,'#222',{out:0});top.position.set(0,2.3,-2);g.add(top);
 const sign=box(5,1,0.15,'#1c4e9a',{out:0.03});sign.position.set(-0.5,7.2,-4);g.add(sign);
 const clerk=person({hat:'cap',capc:'#1f3f7a',shirt:'#2f6f9f',skin:'#d9a678'});clerk.g.position.set(2.5,0,-3.5);g.add(clerk.g);
 const cp=cooper();cp.g.position.set(-3,0,0);g.add(cp.g);const tick=box(0.5,0.02,0.25,'#fff',{out:0});tick.position.set(0,2.35,-1.3);g.add(tick);
 const bc=box(0.9,0.65,0.25,'#2b1b10');bc.position.set(-4.4,0.35,0.3);g.add(bc);
 const q=[0,1].map(k=>{const p=person({shirt:['#8a4f9e','#3a9a5a'][k],skin:'#e8b88a'});p.g.position.set(-6-k*2,0,2+k*0.5);p.g.rotation.y=0.6;g.add(p.g);return p});
 st[1]={g,u(lt){setSky('#b9d8ee',60,200);sun.intensity=2.0;
  cp.pose({walk:0,armRx:lt>2?-0.5:0,armLx:0,look:lt>3?0:-0.2,mouth:0.1});clerk.pose({walk:0,armLx:lt>2.1?-0.7:0,brow:0.1,mouth:lt>1.5?0.5:0.1});
  tick.position.set(0.5-sm((lt-2.4)/0.5)*3.5,2.35,-1.3+sm((lt-2.4)/0.5)*0.9);tick.visible=lt>1.8;
  q.forEach((p,k)=>p.pose({walk:0,mouth:0}));
  pl.position.x=-3+Math.sin(lt*0.3)*0.5;
  return keyCam(lt,[[0,[8,5,10],[-1,3,-2],50],[3,[0,3.8,6],[-1.5,3.0,-2],40],[6.2,[-3.6,3.3,3.4],[-2.8,3.2,0],32]])},light:[10,30,14]}}
// ===== 2: cabina — la nota =====
function cabin(g){const fl=box(8,0.3,60,'#7b6a58',{out:0,cast:false});fl.position.set(0,-0.15,-20);g.add(fl);
 for(const s of[-1,1]){const w=box(0.3,6,60,'#e7e2d6',{out:0,cast:false});w.position.set(s*4.2,3,-20);g.add(w);
  for(let k=0;k<14;k++){const win=box(0.2,1.3,1.0,'#8fd0ff',{out:0.03,cast:false});win.position.set(s*4.0,3.4,-34+k*4);g.add(win)}}
 const ce=box(8.6,0.3,60,'#f1ede2',{out:0,cast:false});ce.position.set(0,6.2,-20);g.add(ce);
 for(let r=0;r<12;r++)for(const s of[-1,1])for(const o of[0,1]){const st=seat(['#3d5a80','#4d6e96'][(r+o)%2]);st.position.set(s*(2.0+o*1.25)+(s>0?0.2:-0.2)*0,0,-30+r*4);g.add(st)}
 return g}
{const g=stage(2);cabin(g);const cp=cooper();cp.g.position.set(-3.2,0.4,-4);cp.g.rotation.y=Math.PI/2*0.2;g.add(cp.g);
 const fa=person({hat:'cap',capc:'#1f3f7a',shirt:'#3a6fb5',skin:'#e8b88a'});fa.g.position.set(-0.2,0,0);fa.g.rotation.y=-Math.PI/2+0.4;g.add(fa.g);
 const note=box(0.45,0.02,0.6,'#fffbe8',{out:0});note.position.set(-0.9,2.3,-0.3);g.add(note);
 const mark=box(0.35,1.1,0.1,'#ffd400',{out:0.08});mark.position.set(-0.2,5.4,0);const dot=box(0.35,0.35,0.1,'#ffd400',{out:0.08});dot.position.set(-0.2,4.5,0);g.add(mark,dot);
 const bomb=sprite(3.2,1.6,(c,w,h)=>{c.fillStyle='#fff';c.strokeStyle='#222';c.lineWidth=8;c.beginPath();c.roundRect(10,10,w-20,h-20,40);c.fill();c.stroke();c.fillStyle='#111';c.font='bold 130px sans-serif';c.textAlign='center';c.fillText('💣',w/2,h*0.72)});bomb.position.set(-0.2,6.0,0);g.add(bomb);
 st[2]={g,u(lt){setSky('#6c7a8a',20,80);sun.intensity=1.2;hemi.intensity=2.0;
  cp.pose({walk:0,armRx:lt>1.1&&lt<2?-1.3:-0.1,armLx:0,mouth:0});
  fa.pose({walk:0,armLx:lt>1.8?-1.0:0.1,brow:lt>2.6?-0.4:0.1,mouth:lt>2.8?1:0.1,tilt:lt>2.9?Math.sin(lt*14)*0.05:0,hop:lt>3.0?Math.abs(Math.sin(lt*9))*0.15:0});
  note.position.set(lerp(-2.6,-0.9,sm((lt-1.1)/0.8)),lerp(2.3,2.6,sm((lt-1.1)/0.8)),lerp(-3.4,-0.3,sm((lt-1.1)/0.8)));note.visible=lt<3.2&&lt>1.0;
  const sh=lt>3.0;mark.visible=dot.visible=sh&&Math.floor(lt*4)%2==0||lt>3.9;bomb.visible=lt>3.0;bomb.position.y=6.0+Math.sin(lt*5)*0.08;
  return keyCam(lt,[[0,[0.3,3.4,8],[-1.2,2.8,-3],52],[2,[1.2,3.2,3.8],[-1.6,2.9,-2.2],42],[3.4,[1.8,3.6,3.2],[-0.2,3.6,-0.3],38],[4.6,[1.0,3.6,2.2],[-0.2,3.6,-0.3],34]])},light:[8,26,10]}}
// ===== 3: exigencias =====
{const g=stage(3);const bg=box(30,16,0.5,'#243447',{out:0,cast:false});bg.position.set(0,8,-8);g.add(bg);const fl=box(30,0.3,30,'#6b5a4a',{out:0,cast:false});fl.position.y=-0.15;g.add(fl);
 const tb=box(8,1.2,4,'#7a5a3a');tb.position.set(0,0.6,0);g.add(tb);
 const cs=new THREE.Group();cs.position.set(-1.8,1.5,0);g.add(cs);const bot=box(2.4,0.3,1.6,'#2b1b10');cs.add(bot);const lid=pivot(cs,0,0.15,-0.8);const lb=box(2.4,0.3,1.6,'#2b1b10');lb.position.set(0,0,0.8);lid.add(lb);
 const bm=new THREE.Group();bm.position.set(0,0.35,0);cs.add(bm);for(let k=0;k<4;k++){const c=M(new THREE.CylinderGeometry(0.16,0.16,1.1,10),'#c0262d');c.rotation.z=Math.PI/2;c.position.set(0,k*0.0,-0.5+k*0.33);bm.add(c)}
 const wire=box(1.8,0.03,0.03,'#e0c020',{out:0});wire.position.set(0,0.3,0.2);bm.add(wire);const bat=box(0.5,0.3,0.4,'#222');bat.position.set(0.7,0.2,0.4);bm.add(bat);
 const bag=new THREE.Group();const sk=M(S(0.9,16,12),'#3b9a5f');sk.scale.set(1,1.1,1);bag.add(sk);const nk=box(0.5,0.35,0.5,'#2e7a4a');nk.position.y=1.0;bag.add(nk);
 const lab=sprite(1.4,0.7,(c,w,h)=>{c.fillStyle='#fff';c.font='900 150px sans-serif';c.textAlign='center';c.strokeStyle='#123';c.lineWidth=20;c.strokeText('$200K',w/2,h*0.72);c.fillText('$200K',w/2,h*0.72)});lab.position.set(0,0,1.0);bag.add(lab);bag.position.set(2.2,1.9,0);g.add(bag);
 const chutes=[0,1,2,3].map(k=>{const p=new THREE.Group();const b=box(1.3,1.5,0.6,'#e67e22');p.add(b);const st=box(0.12,1.2,0.05,'#222',{out:0});st.position.set(0.4,0,0.32);p.add(st);const s2=st.clone();s2.position.x=-0.4;p.add(s2);p.position.set(-4+k*2.7,0,3.2);g.add(p);return p});
 const cp=cooper();cp.g.position.set(0,0,-4.5);g.add(cp.g);
 st[3]={g,u(lt){dark('#1c2a3c');sun.intensity=1.6;hemi.intensity=1.6;sun.color.set('#fff2d9');
  lid.rotation.x=-1.3*sm((lt-0.5)/0.5);bm.visible=lt>0.7;cs.rotation.y=Math.sin(lt*0.5)*0.1;
  const b=sm((lt-2.0)/0.35);bag.scale.setScalar(Math.max(0.001,b*(1+0.2*Math.sin(Math.min(1,(lt-2)/0.5)*Math.PI))));bag.position.y=1.9+Math.sin(lt*3)*0.08+(1-b)*1;
  chutes.forEach((p,k)=>{const t=sm((lt-2.6-k*0.28)/0.25);p.scale.setScalar(Math.max(0.001,t*(1+0.25*Math.sin(Math.min(1,(lt-2.6-k*0.28)/0.4)*Math.PI))));p.position.y=1.8+0*k+Math.sin(lt*2+k)*0.06});
  cp.pose({walk:0,armRx:-0.2,armLx:-0.2,brow:0.2,mouth:0});
  return keyCam(lt,[[0,[-6,5,9],[-1,2.4,0],48],[2,[0,4,8],[0,2.4,0],46],[4.6,[2,3.6,11],[0,2.6,1],56]])},light:[10,30,14]}}
// ===== 4: whisky =====
{const g=stage(4);cabin(g);const cp=cooper();cp.g.position.set(-3.2,0.4,-4);cp.g.rotation.y=Math.PI/2*0.15;g.add(cp.g);
 const gl=M(new THREE.CylinderGeometry(0.2,0.17,0.5,10),'#d9a441',{out:0.06});gl.position.set(0,-0.9,0.12);cp.armR.add(gl);const ice=box(0.12,0.12,0.12,'#e8f6ff',{out:0});ice.position.set(0,0.28,0);gl.add(ice);
 const lights=new THREE.InstancedMesh(S(0.15,6,5),new THREE.MeshBasicMaterial({color:'#ffd77a'}),60);g.add(lights);const o=new THREE.Object3D();
 const nightwin=box(0.05,2.2,3,'#0b1226',{out:0,cast:false});nightwin.position.set(-4.0,3.4,-4.7);g.add(nightwin);
 st[4]={g,u(lt){setSky('#4a5666',20,90);sun.intensity=0.9;hemi.intensity=1.9;sun.color.set('#ffd9a0');
  const sip=Math.max(0,Math.sin((lt-0.7)*1.6));cp.pose({walk:0,armRx:-1.4*clamp(sip*2,0,1),armLx:-0.2,nod:-0.15*sip,mouth:0});
  for(let i=0;i<60;i++){const u=((rnd(i)*3+lt*0.25)%3)/3;o.position.set(-3.9,2.5+rnd(i*3)*1.8-0.9,-6.2+u*3.2*1);o.scale.setScalar(rnd(i*5)>0.3?1:0.6);o.updateMatrix();lights.setMatrixAt(i,o.matrix)}lights.instanceMatrix.needsUpdate=true;
  return keyCam(lt,[[0,[1.5,4,2],[-3.2,2.9,-4.2],46],[4.6,[-0.4,3.4,-1.4],[-3.2,3.0,-4.1],34]])},light:[8,26,10]}}
// ===== 5: aterrizaje Seattle =====
{const g=stage(5);g.add(ground('#40434d',500,40));const pl=plane();pl.position.set(0,2.2,-12);pl.rotation.y=Math.PI/2;g.add(pl);
 const st_=box(2.2,2.4,0.4,'#bfc3cc');st_.position.set(7.8,1.2,-12);g.add(st_);
 const tr=new THREE.Group();const tb=box(2.4,1.4,4,'#2f4a7a');tb.position.y=1.0;tr.add(tb);const wl=[[-1.1,-1.3],[1.1,-1.3],[-1.1,1.3],[1.1,1.3]];wl.forEach(p=>{const w=M(new THREE.CylinderGeometry(0.5,0.5,0.3,14),'#222',{out:0.05});w.rotation.z=Math.PI/2;w.position.set(p[0],0.5,p[1]);tr.add(w)});g.add(tr);
 const pax=[0,1,2,3,4,5].map(k=>{const p=person({shirt:['#8a4f9e','#3a9a5a','#d9822b','#c0392b','#3a7ca5','#6b4a9a'][k],skin:['#e8b88a','#d9a678','#f1c9a0'][k%3]});g.add(p.g);return p});
 const agent=person({hat:'fedora',shirt:'#222c3a',skin:'#e8b88a',tie:'#a33'});g.add(agent.g);
 const sack=new THREE.Group();const sk=M(S(0.6,14,10),'#3b9a5f');sack.add(sk);g.add(sack);
 const lamps=[];for(let i=0;i<14;i++){const l=M(S(0.25,8,6),'#ffd77a',{out:0,cast:false});l.material=new THREE.MeshBasicMaterial({color:'#ffd77a'});l.position.set(-30+i*5,0.3,-4+((i%2)*-20));g.add(l)}
 g.add(stars(200,300));
 st[5]={g,u(lt){setSky('#ff9f6b',50,200);sun.intensity=1.4;sun.color.set('#ffb070');hemi.intensity=1.2;
  pax.forEach((p,k)=>{const t0=0.9+k*0.55;const t=clamp((lt-t0)/2.6,0,1);p.g.position.set(7.8,0,-11+0);const x=lerp(7.8,10.5,t),z=lerp(-11,2+k*0.2,t);p.g.position.set(x+k*0.15,Math.max(0,(1-t*3)*0),z);p.g.rotation.y=0.9;p.g.visible=lt>t0;p.pose({walk:t>0&&t<1?1:0,phase:lt*7+k,armLx:-2.5,armRx:-2.5,brow:-0.3,mouth:0.5,hop:0})});
  const tx=lerp(-30,2,sm((lt-0.3)/2.2));tr.position.set(tx,0,1.5);tr.rotation.y=Math.PI/2;agent.g.position.set(lerp(2,6,sm((lt-2.7)/1.2)),0,0.5);agent.g.rotation.y=Math.PI/2;
  agent.pose({walk:lt>2.7?1:0,phase:lt*6,armRx:lt>2.7?-1.2:0,armLx:lt>2.7?-1.2:0,brow:0.1});sack.position.set(lerp(2,6,sm((lt-2.7)/1.2))+0.6,1.8,0.9);sack.visible=lt>2.0&&lt<4.0;
  return keyCam(lt,[[0,[-14,3,12],[2,2.4,-6],50],[2.2,[2,3,12],[8,2.4,-4],46],[4.6,[8,8,18],[8,1.5,-2],44]])},light:[-30,40,20]}}
// ===== 6: despegue nocturno =====
{const g=stage(6);g.add(stars(500,320));const moon=sunDisc(g,-80,70,-200,8,'#f4f1d0');const pl=plane();g.add(pl);
 const cl=[];for(let k=0;k<14;k++){const c=cloud(0,0,0,1.2+rnd(k)*1.4);c.children.forEach(m=>m.material.color.set('#3b4a6b'));c.userData.o=k;g.add(c);cl.push(c)}
 const ex=new THREE.Group();const ff=new THREE.Mesh(new THREE.ConeGeometry(0.5,4,10),new THREE.MeshBasicMaterial({color:'#ff9d3c',transparent:true,opacity:0.7}));ff.rotation.x=-Math.PI/2;ff.position.set(0,2.4,-15.5);g.add(ff);
 st[6]={g,u(lt){dark('#0a1230');sun.intensity=0.8;sun.color.set('#9fb5ff');hemi.intensity=1.0;
  pl.position.set(0,Math.sin(lt*1.2)*0.3,0);pl.rotation.z=Math.sin(lt*0.9)*0.05;pl.userData.stair.rotation.x=-0.95*sm((lt-1.6)/0.8);pl.userData.glow.material.color.setHSL(0.08,1,0.6+0.1*Math.sin(lt*30));ff.scale.set(1,1+0.2*Math.sin(lt*40),1);
  cl.forEach((c,k)=>{c.position.set(-60+rnd(k*3)*120,-6+rnd(k*5)*24,-40+((rnd(k*7)*160-lt*70+80)%160+160)%160-80)});
  return keyCam(lt,[[0,[18,3,10],[0,2,0],48],[2.5,[10,4,-12],[0,1,-8],46],[4.2,[5,3,-26],[0,0.5,-10],42]])},light:[20,40,20]}}
// ===== 7: el salto — tormenta =====
{const g=stage(7);g.add(stars(100,300));const pl=plane();pl.position.set(0,60,0);g.add(pl);
 const fall=cooper();g.add(fall.g);
 const pk=box(0.9,1.1,0.5,'#e67e22',{out:0.05});pk.position.set(0,1.9,-0.5);fall.root.add(pk);
 const forest=new THREE.Group();for(let k=0;k<160;k++){const t=pine();t.position.set((rnd(k)-.5)*200,0,(rnd(k*3)-.5)*200-20);t.scale.setScalar(1+rnd(k*7)*0.8);forest.add(t)}g.add(forest);
 const gr=ground('#16301f',500,40);g.add(gr);
 const rain=new THREE.InstancedMesh(new THREE.BoxGeometry(0.06,1.6,0.06),new THREE.MeshBasicMaterial({color:'#cfe3f5',transparent:true,opacity:0.65}),900);g.add(rain);const o=new THREE.Object3D();
 st[7]={g,u(lt){const fl=(Math.sin(lt*17)>0.97||Math.sin(lt*7+2)>0.985)?1:0;const night=fl?'#8ea6d6':'#0a1020';dark(night);scene.fog.near=20;scene.fog.far=130;sun.intensity=fl?3.2:0.8;hemi.intensity=fl?3:0.9;sun.color.set('#9fb5ff');
  const t=clamp((lt-1.8)/3.2,0,1);const y=lerp(48,2.6,t*t*0.9+t*0.1),z=lerp(-6,0,t);fall.g.position.set(lerp(0,-3,t),y,z);fall.g.rotation.set(0.25+t*2.0,lt*1.1,Math.sin(lt*3)*0.5);
  fall.pose({walk:0,armRx:-2.4+Math.sin(lt*9)*0.5,armLx:-2.4+Math.cos(lt*9)*0.5,mouth:1,brow:-0.3,look:0});fall.g.visible=lt>1.0;
  for(let i=0;i<900;i++){const yy=((60-(lt*50+rnd(i)*120)%60)+60)%60;o.position.set(-25+rnd(i*3)*50,yy,-20+rnd(i*5)*40);o.rotation.z=0.2;o.updateMatrix();rain.setMatrixAt(i,o.matrix)}rain.instanceMatrix.needsUpdate=true;
  pl.position.set(10+lt*12,52,-8);pl.rotation.y=Math.PI/2;pl.rotation.z=0.1;
  const camY=lerp(46,4,Math.min(1,t*1.1));return keyCam(lt,[[0,[-14,50,16],[0,48,-6],52],[1.8,[-14,46,16],[0,46,-4],48],[5.1,[-14,camY+2,14],[-3,camY-1,0],44]])},light:[20,60,20]}}
// ===== 8: búsqueda y el niño que halló el dinero (1980) =====
{const g=stage(8);g.add(ground('#6d8a4a',500,40));const river=box(60,0.2,16,'#3aa6d8',{out:0,cast:false});river.position.set(0,0.0,-12);g.add(river);
 const bank=box(60,0.6,4,'#8a6a4a',{out:0,cast:false});bank.position.set(0,0.3,-3);g.add(bank);
 for(let k=0;k<14;k++){const t=pine();t.position.set(-40+k*6+rnd(k)*3,0,-34-rnd(k+4)*5);t.scale.setScalar(1.3);g.add(t)}
 g.add(cloud(-20,34,-100,2),cloud(30,30,-110,2.2));sunDisc(g,10,40,-140,14,'#fff2b8');
 const kid=bean({hat:'straw',shirt:'#e94f4f',skin:'#e8b88a'});kid.g.scale.setScalar(0.75);kid.g.position.set(1,0,-1.2);g.add(kid.g);const shov=box(0.1,2.0,0.1,'#6b4a2f',{out:0});shov.position.set(0,-0.8,0.1);kid.armR.add(shov);
 const bundles=[0,1,2,3,4].map(k=>{const b=cashBundle();g.add(b);return b});
 const ag=[0,1].map(k=>{const a=person({hat:'fedora',shirt:'#222c3a',skin:'#e8b88a',tie:'#a33'});a.g.position.set(-14-k*3,0,-1);a.g.rotation.y=1.2;g.add(a.g);return a});
 const sp=new THREE.InstancedMesh(S(0.08,5,4),new THREE.MeshBasicMaterial({color:'#fff7a8'}),30);g.add(sp);const o=new THREE.Object3D();
 st[8]={g,u(lt){setSky('#a9dcf5',70,260);sun.intensity=2.3;sun.color.set('#fff1d6');hemi.intensity=1.6;
  const dig=lt<3.6?Math.sin(lt*7):0;kid.pose({walk:0,armRx:-0.9+dig*0.7,armLx:-0.9-dig*0.6,lean:0.25+dig*0.05,brow:lt>3.7?-0.3:0.1,mouth:lt>3.7?1:0.2,hop:lt>3.7?Math.abs(Math.sin(lt*8))*0.4:0});shov.visible=lt<3.7;
  bundles.forEach((b,k)=>{const t=clamp((lt-3.6-k*0.1)/0.5,0,1);b.visible=lt>3.5;const e=1-(1-t)*(1-t);b.position.set(0.6+k*0.55,0.3+e*0.5*(k%2?1:0.6)+Math.max(0,Math.sin(t*3.14))*1.1,-0.2+0.2*Math.sin(k*2));b.rotation.set(0,k*0.7,0.3*k)});
  ag.forEach((a,k)=>{a.pose({walk:1,phase:lt*5+k,lean:0.08,brow:0.15});a.g.position.x=-24-k*3+lt*2.2;a.g.position.z=1;a.g.rotation.y=Math.PI/2});
  for(let i=0;i<30;i++){const u=lt>3.6?((lt-3.6)*1.2+rnd(i))%1:2;o.position.set(1.5+(rnd(i*3)-.5)*3,0.8+u*2.5,(rnd(i*5)-.5)*1.5);o.scale.setScalar(u<1?1-u:0.0001);o.updateMatrix();sp.setMatrixAt(i,o.matrix)}sp.instanceMatrix.needsUpdate=true;
  return keyCam(lt,[[0,[-18,3.4,12],[-14,2.4,0],46],[2.4,[-4,4,12],[0,2,-1],44],[5,[3.5,2.6,5.5],[1.6,1.6,-0.4],34]])},light:[20,50,20]}}
// ===== 9: cierre — el misterio =====
{const g=stage(9);g.add(stars(400,300));const moon=sunDisc(g,0,34,-120,13,'#f4f1d0');
 const hill=M(S(40,24,12),'#0f2417',{out:0});hill.scale.y=0.22;hill.position.set(0,-4,-10);g.add(hill);
 for(let k=0;k<40;k++){const t=pine();const a=rnd(k)*6.28,r=14+rnd(k*3)*35;t.position.set(Math.cos(a)*r,0,-18+Math.sin(a)*r*0.5-r*0.3);t.scale.setScalar(1.2+rnd(k)*1.2);t.traverse(m=>{if(m.material&&m.material.color)m.material.color.multiplyScalar(0.55)});g.add(t)}
 const gr=ground('#0e1d14',500,40);g.add(gr);
 const sil=cooper();sil.g.position.set(-10,0.4,-8);g.add(sil.g);const bc=box(0.9,0.65,0.25,'#2b1b10');bc.position.set(0,-1.0,0.2);sil.armR.add(bc);
 const stamp=sprite(14,5,(c,w,h)=>{c.translate(w/2,h/2);c.rotate(-0.12);c.strokeStyle='#d62828';c.lineWidth=18;c.strokeRect(-230,-90,460,180);c.fillStyle='#d62828';c.font='900 100px sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText('CASO',0,-28);c.fillText('CERRADO',0,60)},512,256);stamp.position.set(0,10,0);g.add(stamp);
 const qm=sprite(14,14,(c,w,h)=>{c.fillStyle='#fff';c.strokeStyle='#111';c.lineWidth=36;c.font='900 420px sans-serif';c.textAlign='center';c.textBaseline='middle';c.strokeText('?',w/2,h/2+20);c.fillText('?',w/2,h/2+20)},512,512);qm.position.set(0,12,-10);g.add(qm);
 st[9]={g,u(lt,dur){dark('#070d1c');scene.fog.near=60;scene.fog.far=260;sun.intensity=0.7;sun.color.set('#b8c8ff');hemi.intensity=0.9;
  const sl=sm((lt-0.8)/0.18);stamp.visible=lt>0.8&&lt<2.6;stamp.scale.set(14*(1+(1-sl)*1.3),5*(1+(1-sl)*1.3),1);stamp.position.set(0,6,2);stamp.material.opacity=1-sm((lt-2.3)/0.3);
  const qq=sm((lt-2.7)/0.5);qm.visible=lt>2.7;qm.scale.set(14*qq*(1+0.05*Math.sin(lt*4)),14*qq*(1+0.05*Math.sin(lt*4)),1);qm.position.set(0,13+Math.sin(lt*2)*0.4,-12);
  sil.g.position.x=-10+lt*1.1;sil.pose({walk:1,phase:lt*5,armRx:0.1,armLx:0.1});
  document.getElementById('fade').style.opacity=clamp((lt-(dur-1.2))/1.1,0,1);
  return keyCam(lt,[[0,[0,5,26],[0,6,-6],48],[4,[0,7,34],[0,9,-8],50],[8,[0,8,42],[0,10,-8],52]])},light:[20,60,20]}}
