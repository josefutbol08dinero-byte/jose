// ===== HIPO: cuerpo por dentro y por fuera =====
const _cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const _glow=(m,col,k)=>{m.material.emissive=m.material.emissive||new THREE.Color();m.material.emissive.set(col);m.material.emissiveIntensity=k};
// ciclo de hipo: devuelve {j: espasmo 0..1, shut: glotis cerrada 0..1, ring: onda 0..1 (o -1)}
const HIC=(lt,P=2.2)=>{const p=((lt+P-0.6)%P);const j=_cl(p/0.07)*(1-_cl((p-0.12)/0.35));const shut=p>0.09&&p<0.7?_cl((p-0.09)/0.03)*(1-_cl((p-0.55)/0.15)):0;const ring=p>0.09&&p<0.8?(p-0.09)/0.7:-1;return {j,shut,ring,p}};
P.torso=(o)=>{const g=new THREE.Group();const mode=o.mode||'breath';const HL=o.hl||[];
 const skinM=new THREE.MeshStandardMaterial({color:o.skin||'#d9a678',roughness:0.85,transparent:true,opacity:1});
 const shell=new THREE.Group();g.add(shell);
 const tor=new THREE.Mesh(new THREE.CapsuleGeometry(3.3,6.2,10,28),skinM);tor.scale.set(1,1,0.62);tor.position.y=5.4;shell.add(tor);
 const nk=new THREE.Mesh(new THREE.CylinderGeometry(1.0,1.2,1.8,20),skinM);nk.position.y=10.9;shell.add(nk);
 const headG=new THREE.Group();headG.position.y=13.2;g.add(headG);
 const hd=new THREE.Mesh(new THREE.SphereGeometry(2.3,32,24),skinM);hd.scale.set(0.95,1.08,1);headG.add(hd);
 const hair=new THREE.Mesh(new THREE.SphereGeometry(2.36,32,16,0,Math.PI*2,0,Math.PI*0.42),new THREE.MeshStandardMaterial({color:'#2a1c14',roughness:0.9,transparent:true,opacity:1}));hair.position.y=0.12;hair.rotation.x=-0.25;headG.add(hair);
 const face=new THREE.Group();headG.add(face);const eyes=[];
 for(const s of[-1,1]){const w=new THREE.Mesh(new THREE.SphereGeometry(0.42,14,10),new THREE.MeshStandardMaterial({color:'#fff',transparent:true}));w.position.set(s*0.8,0.25,2.0);w.scale.set(1,1.15,0.5);face.add(w);const p=new THREE.Mesh(new THREE.SphereGeometry(0.22,10,8),new THREE.MeshBasicMaterial({color:'#1a1210',transparent:true}));p.position.set(s*0.8,0.22,2.2);face.add(p);eyes.push(w,p)}
 const mouth=new THREE.Mesh(new THREE.SphereGeometry(0.42,14,10),new THREE.MeshBasicMaterial({color:'#5a1a1a',transparent:true}));mouth.position.set(0,-0.95,2.05);mouth.scale.set(1,0.25,0.4);face.add(mouth);
 const arms=[];for(const s of[-1,1]){const a=new THREE.Mesh(new THREE.CapsuleGeometry(0.75,5.2,8,14),skinM);a.position.set(s*3.9,6.3,0);a.rotation.z=s*0.12;shell.add(a);arms.push(a)}
 // órganos
 const inner=new THREE.Group();g.add(inner);
 const lungs=[];for(const s of[-1,1]){const l=sm_mesh(new THREE.SphereGeometry(1.2,22,16),'#f08f9c');l.scale.set(1.1,1.75,0.85);l.position.set(s*1.55,7.4,0);inner.add(l);lungs.push(l)}
 const heart=sm_mesh(new THREE.SphereGeometry(0.75,16,12),'#c0262d');heart.position.set(-0.45,6.6,0.6);heart.scale.set(1,1.2,0.9);inner.add(heart);
 const dia=sm_mesh(new THREE.SphereGeometry(3.05,30,14,0,Math.PI*2,0,Math.PI/2.3),'#b8322a');dia.scale.set(1,0.48,0.62);dia.position.y=4.55;inner.add(dia);
 const stom=sm_mesh(new THREE.SphereGeometry(1.25,18,14),'#f0a050');stom.scale.set(1.35,1.0,0.9);stom.position.set(0.95,3.2,0.2);inner.add(stom);
 const liver=sm_mesh(new THREE.SphereGeometry(1.4,16,12),'#8a3a2a');liver.scale.set(1.3,0.75,0.8);liver.position.set(-1.4,3.5,0);inner.add(liver);
 const trach=sm_mesh(new THREE.CylinderGeometry(0.32,0.32,3.2,14),'#eecfc4');trach.position.y=10.0;inner.add(trach);
 for(const s of[-1,1]){const b=sm_mesh(new THREE.CylinderGeometry(0.22,0.22,1.6,10),'#eecfc4');b.position.set(s*0.6,8.4,0);b.rotation.z=s*0.7;inner.add(b)}
 const lar=sm_mesh(new THREE.TorusGeometry(0.45,0.16,8,18),'#e8b4a8');lar.rotation.x=Math.PI/2;lar.position.y=11.5;inner.add(lar);
 const folds=[];for(const s of[-1,1]){const f=sm_mesh(new THREE.BoxGeometry(0.42,0.12,0.6),'#ff6a8a');f.position.set(s*0.22,11.5,0);inner.add(f);folds.push(f)}
 const brain=sm_mesh(new THREE.SphereGeometry(1.55,24,18),'#f2a6b8');brain.scale.set(1.05,0.85,1.2);brain.position.set(0,13.8,-0.2);inner.add(brain);
 const stem=sm_mesh(new THREE.CylinderGeometry(0.28,0.22,1.6,10),'#e890a8');stem.position.set(0,12.3,-0.5);inner.add(stem);
 const node=new THREE.Mesh(new THREE.SphereGeometry(0.33,14,10),new THREE.MeshBasicMaterial({color:'#ffe27a',transparent:true}));node.position.set(0,12.4,-0.3);inner.add(node);
 const V=(x,y,z)=>new THREE.Vector3(x,y,z);
 const nerves=[];const mkN=(pts,col,r=0.09)=>{const c=new THREE.CatmullRomCurve3(pts);const m=new THREE.Mesh(new THREE.TubeGeometry(c,60,r,6,false),new THREE.MeshStandardMaterial({color:col,emissive:col,emissiveIntensity:0.35,roughness:0.6}));inner.add(m);nerves.push({c,m,col});return {c,m}};
 const phr=[-1,1].map(s=>mkN([V(s*0.2,12.0,-0.4),V(s*0.7,10.8,0.1),V(s*1.0,9.0,0.85),V(s*1.4,7.0,0.95),V(s*2.2,5.0,0.6),V(s*2.6,4.5,0.2)],'#ffd23a'));
 const vag=mkN([V(0.3,12.0,-0.5),V(0.5,10.6,-0.4),V(0.45,8.5,-0.6),V(0.5,6.0,-0.6),V(0.8,4.3,-0.2),V(0.95,3.3,0.6)],'#6ad0ff',0.08);
 const pulses=[];for(let i=0;i<18;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(0.2,10,8),new THREE.MeshBasicMaterial({color:'#ffffff'}));inner.add(m);pulses.push(m)}
 const air=[];const airPath=new THREE.CatmullRomCurve3([V(0,12.2,2.6),V(0,12.0,1.2),V(0,11.5,0),V(0,9.0,0),V(0,8.4,0),V(0.9,7.8,0),V(1.6,7.2,0.2)]);
 const airPathL=new THREE.CatmullRomCurve3([V(0,12.2,2.6),V(0,12.0,1.2),V(0,11.5,0),V(0,9.0,0),V(0,8.4,0),V(-0.9,7.8,0),V(-1.6,7.2,0.2)]);
 for(let i=0;i<26;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(0.13,8,6),new THREE.MeshBasicMaterial({color:'#9fe0ff'}));inner.add(m);air.push(m)}
 const ring=new THREE.Mesh(new THREE.TorusGeometry(1,0.08,8,40),new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0}));ring.position.set(0,11.5,0.2);inner.add(ring);
 const ring2=new THREE.Mesh(new THREE.TorusGeometry(1,0.1,8,40),new THREE.MeshBasicMaterial({color:'#ffd23a',transparent:true,opacity:0}));ring2.position.set(0,12.2,2.4);headG.add(ring2);ring2.position.set(0,-1.0,2.3);
 const sparks=[];for(let i=0;i<10;i++){const m=new THREE.Mesh(new THREE.OctahedronGeometry(0.2,0),new THREE.MeshBasicMaterial({color:'#ff3a2a'}));inner.add(m);sparks.push(m)}
 const shellParts=[tor,nk,hd,...arms];
 g.userData.upd=(lt,t)=>{
  const xr=o.xr!==undefined?o.xr:(o.xa!==undefined?o.xa+(o.xb-o.xa)*_cl((lt-(o.xd||0.3))/(o.xdur||1.6)):0);
  const op=1-0.84*sm(xr);skinM.opacity=op;skinM.depthWrite=op>0.95;hair.material.opacity=Math.max(0.15,op);hair.material.depthWrite=op>0.95;eyes.forEach(e=>e.material.opacity=Math.max(0.3,op));mouth.material.opacity=Math.max(0.3,op);
  inner.visible=xr>0.02;
  let inh=0.5-0.5*Math.cos(t*1.5);let H={j:0,shut:0,ring:-1,p:9};
  if(mode==='hic'){inh=0.5-0.5*Math.cos(t*1.1);H=HIC(lt,o.per||2.2)}
  if(mode==='calm'){inh=0.5-0.5*Math.cos(t*0.9)}
  const full=o.full?1+0.35*_cl(lt/2):1;
  dia.position.y=4.55-0.45*inh-1.0*H.j;dia.scale.y=0.48*(1-0.25*inh-0.35*H.j);
  lungs.forEach(l=>{const k=1+0.1*inh+0.14*H.j;l.scale.set(1.1*k,1.75*(1+0.06*inh+0.1*H.j),0.85*k);l.position.y=7.4-0.15*inh-0.25*H.j});
  stom.scale.set(1.35*full,1.0*full,0.9*full);stom.position.y=3.2+(full-1)*1.2-0.3*H.j;
  heart.scale.setScalar(1+0.08*Math.max(0,Math.sin(t*7.5)));
  // glotis
  const open=mode==='hic'?1-H.shut:0.5+0.5*inh;folds.forEach((f,i)=>{const s=i?1:-1;f.position.x=s*(0.08+0.26*open);f.rotation.z=s*0.4*(1-open)+(H.shut>0.5?Math.sin(t*90)*0.15:0)});
  // anillos (el "¡hip!")
  if(H.ring>=0){ring.material.opacity=0.9*(1-H.ring);ring.scale.setScalar(0.6+H.ring*3);ring2.material.opacity=0.9*(1-H.ring);ring2.scale.setScalar(0.5+H.ring*2.2)}else{ring.material.opacity=0;ring2.material.opacity=0}
  // aire
  air.forEach((m,i)=>{let u;if(mode==='hic'){const p=H.p;const k=i/air.length;u=p<0.09?_cl(p/0.09*1.4-k*0.4):(p<0.7?_cl(0.18+k*0.08):((p-0.7)/1.5+k)%1);u=Math.min(u,0.999);m.visible=xr>0.3}else{u=((t*0.45+i/air.length)%1);m.visible=xr>0.3&&o.air!==false}
   const path=i%2?airPath:airPathL;const q=path.getPointAt(_cl(u,0,0.999));m.position.copy(q)});
  // impulsos nerviosos
  const sig=o.sig||(mode==='hic'?'down':'');pulses.forEach((m,i)=>{let nv,u;if(sig==='up'){nv=nerves[2];u=1-((t*0.6+i/6)%1)}else if(sig==='down'){nv=nerves[i%2];u=mode==='hic'?_cl((H.p+(o.per||2.2)-0.35)%(o.per||2.2)/0.4+(i%9)*0.03-0.15):((t*0.6+i/9)%1)}else if(sig==='both'){nv=nerves[i%3];u=i%3===2?1-((t*0.6+i/9)%1):((t*0.6+i/9)%1)}else{m.visible=false;return}
   m.visible=xr>0.3&&u>0.001&&u<0.999;m.position.copy(nv.c.getPointAt(_cl(u,0,0.999)))});
  // brillo de partes resaltadas
  const pk=0.6+0.6*Math.max(0,Math.sin(t*5));
  const HLm={diaphragm:[dia],lungs,stomach:[stom],brain:[brain,stem],glottis:folds.concat([lar]),heart:[heart]};
  for(const k in HLm)HLm[k].forEach(m=>_glow(m,HL.includes(k)?'#ffcc33':'#000000',HL.includes(k)?pk*0.55:0));
  nerves.forEach((n,i)=>{const on=(i<2&&HL.includes('phrenic'))||(i===2&&HL.includes('vagus'));n.m.material.emissiveIntensity=on?0.5+0.9*Math.max(0,Math.sin(t*6)):0.3;n.m.scale.setScalar(1)});
  node.material.opacity=(HL.includes('center')||mode==='hic')?0.5+0.5*Math.max(0,Math.sin(t*6)):0.15;node.scale.setScalar(1+(mode==='hic'?H.j*1.5:0));
  sparks.forEach((m,i)=>{m.visible=!!o.irr&&xr>0.3;const a=t*3+i*0.63;m.position.set(0.95+Math.cos(a)*1.9,3.6+Math.sin(a*1.3)*1.0,0.4+Math.sin(a)*0.8);m.scale.setScalar(0.6+0.6*Math.abs(Math.sin(t*8+i)))});
  // por fuera: sacudida
  const jy=0.35*H.j;shell.position.y=jy;headG.position.y=13.2+jy*1.3;headG.rotation.x=-0.25*H.j+Math.sin(t*0.6)*0.03;mouth.scale.set(1,0.25+0.6*H.j,0.4);
  arms.forEach((a,i)=>{a.rotation.z=(i?1:-1)*(0.12+0.15*H.j)});
  if(o.spin)g.rotation.y=Math.sin(t*0.3)*o.spin};
 g.scale.setScalar(o.s||1);return g};
// glotis en primer plano
P.glottis=(o)=>{const g=new THREE.Group();const hic=o.hic!==false;
 const tube=new THREE.Mesh(new THREE.CylinderGeometry(3,3,12,32,1,true,Math.PI*0.5,Math.PI),new THREE.MeshStandardMaterial({color:'#d9737a',side:THREE.DoubleSide,roughness:0.7}));g.add(tube);
 const rings=[];for(let i=0;i<5;i++){const r=sm_mesh(new THREE.TorusGeometry(3.02,0.18,6,24,Math.PI),'#f0d0c8');r.rotation.y=Math.PI;r.rotation.x=Math.PI/2;r.rotation.z=0;r.position.y=-5+i*1.3-1.0;g.add(r);rings.push(r)}
 const folds=[];for(const s of[-1,1]){const f=sm_mesh(new THREE.CapsuleGeometry(0.55,2.2,8,14),'#ff6a8a');f.rotation.x=Math.PI/2;f.position.set(s*1.6,1.5,-0.5);f.scale.set(1,1.3,1);g.add(f);folds.push(f)}
 const air=[];for(let i=0;i<40;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(0.18,8,6),new THREE.MeshBasicMaterial({color:'#9fe0ff'}));g.add(m);air.push(m)}
 const wave=[];for(let i=0;i<3;i++){const w=new THREE.Mesh(new THREE.TorusGeometry(1,0.12,8,40),new THREE.MeshBasicMaterial({color:'#ffd23a',transparent:true,opacity:0}));w.rotation.x=Math.PI/2;w.position.y=2.2;g.add(w);wave.push(w)}
 g.userData.upd=(lt,t)=>{const H=hic?HIC(lt,o.per||2.4):{j:0,shut:0,ring:-1,p:9};const open=hic?1-H.shut:0.6+0.4*Math.sin(t*1.5);
  folds.forEach((f,i)=>{const s=i?1:-1;f.position.x=s*(0.6+1.4*open);f.position.z=-0.5+(H.shut>0.5?Math.sin(t*80+i)*0.08:0)});
  air.forEach((m,i)=>{const k=i/air.length;let y;if(hic){const p=H.p;if(p<0.09)y=7-((p/0.09)*14+k*6)%14;else if(p<0.7){y=2.2+((k*7+t*0.2)%1)*4.5;}else y=7-((t*1.2+k)%1)*14}else y=7-((t*0.9+k)%1)*14;
   m.position.set(Math.sin(i*2.3)*(y>2&&hic&&H.shut>0.5?2.2:1.3),y,-0.6+Math.cos(i*1.7)*1.2)});
  wave.forEach((w,i)=>{const r=H.ring-i*0.12;if(r>=0&&r<=1){w.material.opacity=0.9*(1-r);w.scale.setScalar(1+r*5)}else w.material.opacity=0})};
 g.scale.setScalar(o.s||1);return g};
// cerebro con tronco y centro de control
P.brainstem=(o)=>{const g=new THREE.Group();
 for(const s of[-1,1]){const h=sm_mesh(new THREE.SphereGeometry(2.6,28,20),'#f2a6b8');h.scale.set(0.95,0.9,1.3);h.position.set(s*1.3,4.2,0);g.add(h)}
 const gy=new THREE.Group();g.add(gy);for(let i=0;i<14;i++){const c=new THREE.Mesh(new THREE.TorusGeometry(1.2+rnd(i)*1.0,0.07,5,24,Math.PI*0.9),new THREE.MeshStandardMaterial({color:'#c97a8f',roughness:0.8}));c.position.set((i%2?1:-1)*(0.8+rnd(i*3)*1.6),4.2+(rnd(i*5)-0.5)*2.6,(rnd(i*7)-0.5)*3.6);c.rotation.set(rnd(i*9)*3,rnd(i*11)*3,0);gy.add(c)}
 const cb=sm_mesh(new THREE.SphereGeometry(1.3,18,12),'#e48aa2');cb.scale.set(1.4,0.7,1);cb.position.set(0,2.2,-2.0);g.add(cb);
 const st=sm_mesh(new THREE.CylinderGeometry(0.75,0.5,5.5,16),'#e48aa2');st.position.set(0,0.3,-0.9);g.add(st);
 const node=new THREE.Mesh(new THREE.SphereGeometry(0.6,16,12),new THREE.MeshBasicMaterial({color:'#ffe27a',transparent:true}));node.position.set(0,1.4,-0.1);g.add(node);
 const halo=new THREE.Mesh(new THREE.SphereGeometry(1.2,16,12),new THREE.MeshBasicMaterial({color:'#ffe27a',transparent:true,opacity:0.2}));halo.position.copy(node.position);g.add(halo);
 const sig=[];for(let i=0;i<14;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(0.2,8,6),new THREE.MeshBasicMaterial({color:i%2?'#ffd23a':'#6ad0ff'}));g.add(m);sig.push(m)}
 g.userData.upd=(lt,t)=>{const k=0.5+0.5*Math.max(0,Math.sin(t*(o.fast?9:4)));node.material.opacity=0.5+0.5*k;halo.scale.setScalar(1+k*0.8);halo.material.opacity=0.12+0.2*k;
  sig.forEach((m,i)=>{const u=((t*0.7+i/sig.length)%1);const inc=i%2===0;const y=inc?-3+u*4.4:1.4-u*4.6;m.position.set((inc?-0.25:0.25),y,-0.1)});g.rotation.y=Math.sin(t*0.3)*0.4};
 g.scale.setScalar(o.s||1);return g};
// renacuajo con branquias
P.tadpole=(o)=>{const g=new THREE.Group();const body=sm_mesh(new THREE.SphereGeometry(2,22,16),'#5a6a3a');body.scale.set(1.3,1,1);g.add(body);
 const belly=sm_mesh(new THREE.SphereGeometry(1.7,18,12),'#c8c08a');belly.scale.set(1.25,0.7,0.9);belly.position.set(0.1,-0.5,0.2);g.add(belly);
 for(const s of[-1,1]){const e=sm_mesh(new THREE.SphereGeometry(0.42,12,10),'#fff');e.position.set(1.7,0.7,s*1.0);g.add(e);const p=new THREE.Mesh(new THREE.SphereGeometry(0.22,8,6),new THREE.MeshBasicMaterial({color:'#111'}));p.position.set(2.05,0.72,s*1.05);g.add(p)}
 const gills=[];for(const s of[-1,1])for(let k=0;k<3;k++){const gl=sm_mesh(new THREE.ConeGeometry(0.25,1.4,6),'#e0607a');gl.position.set(-0.2-k*0.45,0.6,s*1.85);gl.rotation.x=s*1.2;g.add(gl);gills.push(gl)}
 const tail=[];let prev=g;for(let k=0;k<6;k++){const seg=new THREE.Group();seg.position.x=k===0?-2.4:-1.0;prev.add(seg);const fin=sm_mesh(new THREE.BoxGeometry(1.1,1.6-k*0.2,0.12),'#6a7a4a');fin.position.x=-0.5;seg.add(fin);tail.push(seg);prev=seg}
 const wat=[];for(let i=0;i<20;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(0.15,6,5),new THREE.MeshBasicMaterial({color:'#bfefff',transparent:true,opacity:0.8}));g.add(m);wat.push(m)}
 const lid=sm_mesh(new THREE.BoxGeometry(0.1,0.7,0.9),'#ff6a8a');lid.position.set(1.0,0.0,0);g.add(lid);
 g.userData.upd=(lt,t)=>{tail.forEach((s,k)=>s.rotation.y=Math.sin(t*6-k*0.7)*0.35);gills.forEach((gl,i)=>gl.scale.setScalar(1+0.25*Math.sin(t*5+i)));
  const H=HIC(lt,1.8);lid.rotation.z=H.shut*1.2;body.scale.set(1.3,1+0.08*H.j,1);
  wat.forEach((m,i)=>{const u=((t*0.5+i/20)%1);if(u<0.5){m.position.set(3.2-u*6,-0.3+Math.sin(i)*0.3,Math.cos(i)*0.4)}else{const v=(u-0.5)*2;m.position.set(0.2-v*1.5,0.6+v*0.5,(i%2?1:-1)*(1.4+v*2.5))}});
  g.position.y+=0;g.rotation.y=Math.sin(t*0.4)*0.3};
 g.scale.setScalar(o.s||1);return g};
// bebé en el vientre
P.womb=(o)=>{const g=new THREE.Group();const sh=new THREE.Mesh(new THREE.SphereGeometry(5,32,24),new THREE.MeshStandardMaterial({color:'#f0a0a8',transparent:true,opacity:0.28,roughness:0.5,depthWrite:false}));g.add(sh);
 const fl=new THREE.Mesh(new THREE.SphereGeometry(4.6,28,20),new THREE.MeshBasicMaterial({color:'#ffd0b0',transparent:true,opacity:0.15,depthWrite:false}));g.add(fl);
 const b=new THREE.Group();g.add(b);const sk='#f2c0a0';const head=sm_mesh(new THREE.SphereGeometry(1.5,22,16),sk);head.position.set(0.6,1.3,0);b.add(head);
 const bod=sm_mesh(new THREE.SphereGeometry(1.6,20,14),sk);bod.scale.set(0.95,1.25,0.9);bod.position.set(-0.3,-0.9,0);bod.rotation.z=0.5;b.add(bod);
 for(const s of[-1,1]){const lg=sm_mesh(new THREE.CapsuleGeometry(0.45,1.6,6,10),sk);lg.position.set(0.6,-2.2,s*0.7);lg.rotation.z=1.5;b.add(lg);const ar=sm_mesh(new THREE.CapsuleGeometry(0.35,1.2,6,10),sk);ar.position.set(1.2,-0.2,s*0.8);ar.rotation.z=0.8;b.add(ar)}
 for(const s of[-1,1]){const e=new THREE.Mesh(new THREE.SphereGeometry(0.12,6,5),new THREE.MeshBasicMaterial({color:'#5a3a30'}));e.position.set(1.7,1.55,s*0.5);b.add(e)}
 const cord=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new THREE.Vector3(-0.2,-1,0.8),new THREE.Vector3(-1.5,-1.8,1.6),new THREE.Vector3(-3,-0.5,1.0),new THREE.Vector3(-4.4,0.5,0)]),30,0.22,6,false),SM('#c8607a'));g.add(cord);
 g.userData.upd=(lt,t)=>{const H=HIC(lt,1.6);b.position.y=0.5*H.j+Math.sin(t*0.8)*0.1;b.rotation.z=Math.sin(t*0.5)*0.05-0.12*H.j;sh.scale.setScalar(1+0.02*H.j)};
 g.scale.setScalar(o.s||1);return g};
P.glass=(o)=>{const g=new THREE.Group();const gl=new THREE.Mesh(new THREE.CylinderGeometry(0.9,0.75,2.4,20,1,true),new THREE.MeshStandardMaterial({color:'#e8f4ff',transparent:true,opacity:0.35,side:THREE.DoubleSide,roughness:0.1}));gl.position.y=1.2;g.add(gl);
 const w=new THREE.Mesh(new THREE.CylinderGeometry(0.85,0.72,1.7,20),new THREE.MeshStandardMaterial({color:'#5ab4ff',transparent:true,opacity:0.7}));w.position.y=0.9;g.add(w);
 const ice=[];for(let i=0;i<3;i++){const c=new THREE.Mesh(new THREE.BoxGeometry(0.45,0.45,0.45),new THREE.MeshStandardMaterial({color:'#ffffff',transparent:true,opacity:0.8}));g.add(c);ice.push(c)}
 g.userData.upd=(lt,t)=>{ice.forEach((c,i)=>{c.position.set(Math.sin(t+i*2)*0.35,1.55+Math.sin(t*2+i)*0.06,Math.cos(t+i*2)*0.35);c.rotation.y=t+i})};g.scale.setScalar(o.s||1);return g};
