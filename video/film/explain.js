// =============== ESTILO "EXPLICATIVO" (low-poly pastel, infografía) ===============
Object.assign(LOOKS,{
 ex_sunset:{top:'#7a6688',bot:'#f2b48c',fog:'#e6a98e',fn:70,ff:420,sun:['#ffd9b8',2.1,[-40,60,40]],hemi:['#ffe3d6','#a8788c',1.25],rim:0.0,bloom:0.05,grade:['#000','#000'],ground:'#ecc9bd',hills:'#7c5d78'},
 ex_day:{top:'#86bfe6',bot:'#f8e6cf',fog:'#f1dcc6',fn:70,ff:420,sun:['#fff2dc',2.3,[40,70,30]],hemi:['#e4f1ff','#b89a86',1.3],rim:0.0,bloom:0.05,grade:['#000','#000'],ground:'#efd6c4',hills:'#8f8aa8'},
 ex_night:{top:'#1a1740',bot:'#6a4a7a',fog:'#40305c',fn:50,ff:380,sun:['#b8b4ff',1.2,[30,50,30]],hemi:['#7a78c8','#3a2a50',1.0],rim:0.0,bloom:0.1,grade:['#000','#000'],ground:'#8d6f9a',hills:'#3a2a58'},
 ex_dark:{top:'#26190f',bot:'#3a2616',fog:'#2a1c10',fn:40,ff:200,sun:['#ffe0b8',2.2,[10,40,30]],hemi:['#ffd9b0','#4a3020',1.1],rim:0.0,bloom:0.05,grade:['#000','#000'],ground:'#8a5a34',hills:'#3a2616'},
 ex_gray:{top:'#8a8f9c',bot:'#d6d8de',fog:'#cfd2d9',fn:60,ff:360,sun:['#ffffff',2.0,[30,60,40]],hemi:['#eef1ff','#9a9aa8',1.3],rim:0.0,bloom:0.05,grade:['#000','#000'],ground:'#dcdde4',hills:'#9a9ab0'},
 ex_green:{top:'#7fb9a0',bot:'#f3f0d0',fog:'#e2e6c8',fn:70,ff:420,sun:['#fff4d0',2.2,[40,70,30]],hemi:['#eaf7e6','#9aa070',1.3],rim:0.0,bloom:0.05,grade:['#000','#000'],ground:'#d9d9a8',hills:'#6f9a80'},
});
const zigTex=(a,b)=>{const t=tex((c,w,h)=>{c.fillStyle=a;c.fillRect(0,0,w,h);c.fillStyle=b;for(let y=0;y<h;y+=64)for(let x=0;x<w;x+=64){c.beginPath();c.moveTo(x,y+64);c.lineTo(x+32,y);c.lineTo(x+64,y+64);c.closePath();c.fill()}},256,256);t.wrapS=t.wrapT=THREE.RepeatWrapping;return t};
const colorHex=(c,k)=>'#'+new THREE.Color(c).multiplyScalar(k).getHexString();
ENV.diorama=(g,L,o)=>{const gt=zigTex(L.ground,colorHex(L.ground,o.zig||0.93));gt.repeat.set(70,70);
 const fl=new THREE.Mesh(new THREE.PlaneGeometry(900,900),new THREE.MeshStandardMaterial({map:gt,roughness:1,flatShading:true}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;g.add(fl);
 if(o.hills!==false){for(let k=0;k<3;k++){const c=new THREE.Color(L.hills).lerp(new THREE.Color(L.fog||'#ffffff'),0.2+k*0.22);for(let i=0;i<7;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(1,6,4),new THREE.MeshStandardMaterial({color:c,roughness:1,flatShading:true}));m.scale.set(70+rnd(i+k*9)*60,16+rnd(i*3+k)*16+k*6,40);m.position.set(-240+i*85+(k%2)*30,-3,-190-k*70);g.add(m)}}}
 return null};
// ---- humanos low-poly ----
function human(o={}){const g=new THREE.Group();const skin=o.skin||['#f1c9a8','#d9a678','#b98462','#8a5a3c'][(o.seed||0)%4];const shirt=o.shirt||['#e8603a','#3a7cc5','#e8c23a','#6b4aa5','#3aa56b','#d8d8e0'][(o.seed||0)%6];const pants=o.pants||'#2d3350';
 const mk=(geo,col)=>{const m=new THREE.Mesh(geo,new THREE.MeshStandardMaterial({color:col,roughness:0.9,flatShading:true}));m.castShadow=true;return m};
 const torso=mk(new THREE.BoxGeometry(0.9,1.1,0.5),shirt);torso.position.y=2.0;g.add(torso);const head=mk(new THREE.SphereGeometry(0.34,7,6),skin);head.position.y=2.9;g.add(head);
 const hair=mk(new THREE.SphereGeometry(0.36,7,5,0,Math.PI*2,0,Math.PI*0.5),o.hair||['#2a1c14','#5a3a22','#c8a050','#111'][(o.seed||0)%4]);hair.position.y=2.95;g.add(hair);
 const legL=new THREE.Group(),legR=new THREE.Group();legL.position.set(-0.22,1.45,0);legR.position.set(0.22,1.45,0);for(const l of[legL,legR]){const lg=mk(new THREE.BoxGeometry(0.36,1.4,0.4),pants);lg.position.y=-0.7;l.add(lg);const sh=mk(new THREE.BoxGeometry(0.4,0.2,0.6),'#1a1a1a');sh.position.set(0,-1.45,0.08);l.add(sh);g.add(l)}
 const armL=new THREE.Group(),armR=new THREE.Group();armL.position.set(-0.6,2.45,0);armR.position.set(0.6,2.45,0);for(const a of[armL,armR]){const ar=mk(new THREE.BoxGeometry(0.28,1.0,0.3),shirt);ar.position.y=-0.5;a.add(ar);const hd=mk(new THREE.SphereGeometry(0.15,5,4),skin);hd.position.y=-1.05;a.add(hd);g.add(a)}
 const hat=o.hat==='top'?(()=>{const h=new THREE.Group();const br=mk(new THREE.CylinderGeometry(0.55,0.55,0.06,10),'#1a1a1a');const cr=mk(new THREE.CylinderGeometry(0.34,0.36,0.6,10),'#1a1a1a');cr.position.y=0.33;h.add(br,cr);h.position.y=3.2;return h})():o.hat==='crown'?(()=>{const h=new THREE.Group();const b=mk(new THREE.CylinderGeometry(0.34,0.3,0.3,5),'#f0c030');h.add(b);h.position.y=3.3;return h})():null;if(hat)g.add(hat);
 g.userData={legL,legR,armL,armR,head,torso};g.scale.setScalar(o.s||1);return g}
function poseHuman(h,t,o={}){const u=h.userData;const w=o.walk||0;u.legL.rotation.x=Math.sin(t*6)*0.6*w;u.legR.rotation.x=-Math.sin(t*6)*0.6*w;u.armL.rotation.x=-Math.sin(t*6)*0.5*w+(o.armL||0);u.armR.rotation.x=Math.sin(t*6)*0.5*w+(o.armR||0);u.torso.position.y=2.0+Math.abs(Math.sin(t*6))*0.05*w}
// ---- props explicativos ----
const SM=(col,rg=0.9)=>new THREE.MeshStandardMaterial({color:col,roughness:rg,flatShading:true});
const sm_mesh=(geo,col,cast=true)=>{const m=new THREE.Mesh(geo,SM(col));m.castShadow=cast;m.receiveShadow=true;return m};
const signTex=(txt,bg,fg,w=256,h=64)=>tex((c,ww,hh)=>{c.fillStyle=bg;c.fillRect(0,0,ww,hh);c.fillStyle=fg;c.font='bold '+Math.floor(hh*0.5)+'px Inter,sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText(txt,ww/2,hh/2+2)},w,h);
P.bank=(o)=>{const g=new THREE.Group();const W=o.w||12,D=o.d||9,Hh=o.h||6;const col=o.col||'#f4eee8';
 for(let k=0;k<3;k++){const st=sm_mesh(new THREE.BoxGeometry(W+4-k*1.2,0.35,D+3-k*0.8),'#e8e0da');st.position.y=0.18+k*0.35;g.add(st)}
 const body=sm_mesh(new THREE.BoxGeometry(W,Hh,D),col);body.position.y=1.05+Hh/2;g.add(body);
 const n=o.cols||6;for(let k=0;k<n;k++){const c=sm_mesh(new THREE.CylinderGeometry(0.42,0.46,Hh,8),col);c.position.set(-W/2+0.7+k*(W-1.4)/(n-1),1.05+Hh/2,D/2+0.6);g.add(c)}
 const ent=sm_mesh(new THREE.BoxGeometry(W+1,0.5,1.6),col);ent.position.set(0,1.05+Hh+0.25,D/2+0.6);g.add(ent);
 const pg=new THREE.CylinderGeometry(W*0.6,W*0.6,1.2,3);pg.scale(1,1,0.34);const ped=sm_mesh(pg,col);ped.rotation.x=-Math.PI/2;ped.position.set(0,1.05+Hh+0.5+W*0.6*0.34*0.5+0.4,D/2+0.6);g.add(ped);
 const dome=sm_mesh(new THREE.SphereGeometry(W*0.22,10,6,0,Math.PI*2,0,Math.PI/2),'#f8f3ee');dome.position.set(0,1.05+Hh+2.4,0);g.add(dome);const sp=sm_mesh(new THREE.CylinderGeometry(0.06,0.06,1.2,5),'#d8d2cc');sp.position.set(0,1.05+Hh+W*0.22+2.6,0);g.add(sp);
 const door=sm_mesh(new THREE.BoxGeometry(1.4,2.4,0.15),'#6b4a30');door.position.set(0,2.2,D/2+0.02);g.add(door);
 if(o.label){const s=new THREE.Mesh(new THREE.PlaneGeometry(4.4,0.8),new THREE.MeshBasicMaterial({map:signTex(o.label,'#e8e0da','#4a4038',256,48)}));s.position.set(0,1.05+Hh+0.28,D/2+1.45);g.add(s)}
 g.scale.setScalar(o.s||1);return g};
P.factory=(o)=>{const g=new THREE.Group();const col=o.col||'#d97c4a';const b=sm_mesh(new THREE.BoxGeometry(11,5,7),col);b.position.y=2.5;g.add(b);for(let k=0;k<3;k++){const s=sm_mesh(new THREE.CylinderGeometry(0,2.0,2.4,3),colorHex(col,0.9));s.rotation.set(0,0,Math.PI/2);s.scale.set(1,1,1);s.rotation.z=Math.PI/2;s.position.set(-3.6+k*3.6,5.6,0);s.rotation.y=Math.PI/2;g.add(s)}
 const ch=sm_mesh(new THREE.CylinderGeometry(0.7,0.9,9,8),'#b5502e');ch.position.set(4.2,7.2,-1.5);g.add(ch);for(let k=0;k<3;k++){const w=sm_mesh(new THREE.BoxGeometry(1.2,1.4,0.1),'#34436a');w.position.set(-3.5+k*3.5,2.4,3.55);g.add(w)}
 const sm=[];for(let k=0;k<5;k++){const m=new THREE.Mesh(new THREE.SphereGeometry(1,6,4),new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0.5}));g.add(m);sm.push(m)}
 g.userData.upd=(lt,t)=>{sm.forEach((m,k)=>{const u=((t*0.25+k/5)%1);m.position.set(4.2+u*3,11.8+u*8,-1.5);m.scale.setScalar(0.8+u*2);m.material.opacity=0.5*(1-u)})};g.scale.setScalar(o.s||1);return g};
P.bluehouse=(o)=>{const g=new THREE.Group();const b=sm_mesh(new THREE.BoxGeometry(7,4.5,6),o.col||'#6a9fd8');b.position.y=2.25;g.add(b);const r=sm_mesh(new THREE.ConeGeometry(5.6,2.8,4),'#9b5a4a');r.rotation.y=Math.PI/4;r.position.y=5.9;r.scale.set(1,1,0.85);g.add(r);const ch=sm_mesh(new THREE.BoxGeometry(0.9,2,0.9),'#a8604a');ch.position.set(1.8,6.6,-0.8);g.add(ch);for(let k=0;k<3;k++){const w=sm_mesh(new THREE.BoxGeometry(1,1.1,0.1),'#2f3f66');w.position.set(-2.2+k*2.2,2.6,3.05);g.add(w)}g.scale.setScalar(o.s||1);return g};
const billTex=tex((c,w,h)=>{c.fillStyle='#b7d2a6';c.fillRect(0,0,w,h);c.strokeStyle='#7da06c';c.lineWidth=4;c.strokeRect(8,8,w-16,h-16);c.beginPath();c.arc(w/2,h/2,34,0,6.3);c.stroke();c.fillStyle='#6a8f5a';c.font='bold 34px sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText('100',w/2,h/2+2);c.fillText('100',44,36);c.fillText('100',w-44,h-36)},256,128);
function bundleMats(){return [SM('#c9ddb8'),SM('#c9ddb8'),new THREE.MeshStandardMaterial({map:billTex,roughness:0.9}),SM('#b4cba2'),SM('#c9ddb8'),SM('#c9ddb8')]}
P.bundle=(o)=>{const g=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(3.2,1.1,1.6),bundleMats());b.castShadow=true;b.receiveShadow=true;g.add(b);const bd=sm_mesh(new THREE.BoxGeometry(0.7,1.14,1.64),'#f0cf7a');g.add(bd);g.scale.setScalar(o.s||1);g.userData.upd=(lt,t)=>{if(o.spin)g.rotation.y=Math.sin(t*0.5)*0.3};return g};
P.moneypile=(o)=>{const g=new THREE.Group();const n=o.n||300,layout=o.layout||'pyramid';const geo=new THREE.BoxGeometry(1.5,0.5,0.8);const m=new THREE.InstancedMesh(geo,SM('#c4dbb4'),n);m.castShadow=true;m.receiveShadow=true;const d=new THREE.Object3D();let i=0;
 if(layout==='pyramid'){let layer=0;const base=Math.ceil(Math.sqrt(n/1.6));for(let l=0;l<base&&i<n;l++){const side=Math.max(1,base-l);for(let x=0;x<side&&i<n;x++)for(let z=0;z<side&&i<n;z++){d.position.set((x-side/2+0.5)*1.65+(l%2)*0.4,0.25+l*0.52,(z-side/2+0.5)*0.9);d.updateMatrix();m.setMatrixAt(i++,d.matrix)}}}
 else if(layout==='grid'){const cols=Math.ceil(Math.sqrt(n*1.5));for(;i<n;i++){d.position.set((i%cols-cols/2)*1.65,0.25,(Math.floor(i/cols)-cols/3)*0.9);d.updateMatrix();m.setMatrixAt(i,d.matrix)}}
 else{for(;i<n;i++){d.position.set(0,0.25+i*0.52,0);d.rotation.y=i*0.2;d.updateMatrix();m.setMatrixAt(i,d.matrix)}}
 g.add(m);g.scale.setScalar(o.s||1);return g};
P.crowd=(o)=>{const g=new THREE.Group();const n=o.n||120,cols=o.cols||20;const hs=[];for(let i=0;i<n;i++){const h=human({seed:i,s:o.s||1});h.position.set((i%cols-cols/2)*1.9,0,-Math.floor(i/cols)*2.3);h.rotation.y=o.face??0;h.userData.i=i;g.add(h);hs.push(h)}
 g.userData.upd=(lt,t)=>{hs.forEach((h,i)=>{h.userData.torso.position.y=2.0+Math.sin(t*1.6+i)*0.02;h.userData.head.rotation.y=Math.sin(t*0.7+i*1.3)*0.3;h.userData.armL.rotation.x=Math.sin(t*1.2+i)*0.08})};return g};
P.throne=(o)=>{const g=new THREE.Group();const pl=sm_mesh(new THREE.BoxGeometry(9,0.7,5),'#8f6a46');pl.position.y=0.35;g.add(pl);const s=sm_mesh(new THREE.BoxGeometry(2.4,0.8,2.2),'#e6a82c');s.position.y=1.1;g.add(s);const bk=sm_mesh(new THREE.BoxGeometry(2.6,4.4,0.5),'#e6a82c');bk.position.set(0,3.2,-1.0);g.add(bk);
 for(const x of[-1.3,1.3]){const a=sm_mesh(new THREE.BoxGeometry(0.4,1.2,2.0),'#d99a22');a.position.set(x,1.7,0);g.add(a)}
 const kg=human({seed:5,shirt:'#c0262d',hat:'crown',skin:'#f1c9a8',s:0.8});kg.position.set(0,1.45,0);kg.userData.legL.rotation.x=kg.userData.legR.rotation.x=-1.45;g.add(kg);
 for(const x of[-5.5,5.5]){const ch=sm_mesh(new THREE.BoxGeometry(2.2,1.6,1.6),'#7a5230');ch.position.set(x,0.8,-0.5);g.add(ch)}g.scale.setScalar(o.s||1);return g};
P.carpet=(o)=>{const g=new THREE.Group();const c=new THREE.Mesh(new THREE.PlaneGeometry(o.w||5,o.l||40),SM('#c0262d'));c.rotation.x=-Math.PI/2;c.position.set(0,0.03,-(o.l||40)/2+4);c.receiveShadow=true;g.add(c);return g};
P.banner=(o)=>{const g=new THREE.Group();const b=new THREE.Mesh(new THREE.PlaneGeometry(2.6,6),new THREE.MeshStandardMaterial({color:'#c0262d',side:THREE.DoubleSide}));b.position.y=6;g.add(b);const cr=new THREE.Mesh(new THREE.PlaneGeometry(1.4,1.0),new THREE.MeshBasicMaterial({map:tex((c,w,h)=>{c.fillStyle='#f0c030';c.beginPath();c.moveTo(10,h-14);c.lineTo(10,30);c.lineTo(w*0.3,h*0.55);c.lineTo(w/2,10);c.lineTo(w*0.7,h*0.55);c.lineTo(w-10,30);c.lineTo(w-10,h-14);c.closePath();c.fill()},128,96),transparent:true}));cr.position.set(0,6.8,0.02);g.add(cr);return g};
P.table=(o)=>{const g=new THREE.Group();const t=sm_mesh(new THREE.BoxGeometry(o.w||14,1,o.d||7),'#8a5a34');t.position.y=-0.5;g.add(t);return g};
P.merchants=(o)=>{const g=new THREE.Group();const arr=[];const n=o.n||10;for(let k=0;k<n;k++){const h=human({seed:k,shirt:'#2a2d4a',pants:'#1a1a22',hat:'top',s:0.9});h.position.set((k%2?1:-1)*1.8,0,-Math.floor(k/2)*2.6);const bag=sm_mesh(new THREE.SphereGeometry(0.45,6,5),'#a8793e');bag.position.set(-0.7,0.7,0.2);h.add(bag);g.add(h);arr.push(h)}
 g.userData.upd=(lt,t)=>{arr.forEach((h,k)=>{const adv=(o.march??1)*lt*1.2;h.position.z=-Math.floor(k/2)*2.6+adv;poseHuman(h,t+k*0.3,{walk:o.march===0?0:1})})};return g};
P.bars=(o)=>{const g=new THREE.Group();const vals=o.values||[1,2,3,5,8];const cols=o.colors||['#e8603a','#e8c23a','#3aa56b','#3a7cc5','#6b4aa5','#d8d8e0'];const bars=[];vals.forEach((v,k)=>{const b=sm_mesh(new THREE.BoxGeometry(2,1,2),cols[k%cols.length]);g.add(b);bars.push([b,v])});
 const mx=Math.max(...vals);g.userData.upd=(lt,t)=>{bars.forEach(([b,v],k)=>{const u=sm((lt-0.1*k)/0.9);const hh=Math.max(0.05,(v/mx)*(o.h||10)*u);b.scale.y=hh;b.position.set((k-(vals.length-1)/2)*2.8,hh/2,0)})};return g};
P.globe=(o)=>{const g=new THREE.Group();const t=tex((c,w,h)=>{c.fillStyle='#3a7cc5';c.fillRect(0,0,w,h);c.fillStyle='#6bb06b';for(let i=0;i<12;i++){c.beginPath();c.ellipse(rnd(i)*w,rnd(i*3)*h*0.8+h*0.1,26+rnd(i*5)*60,16+rnd(i*7)*30,rnd(i)*3,0,6.3);c.fill()}},512,256);const m=new THREE.Mesh(new THREE.SphereGeometry(o.r||5,18,12),new THREE.MeshStandardMaterial({map:t,roughness:0.9,flatShading:true}));m.castShadow=true;g.add(m);g.userData.upd=(lt,t)=>{m.rotation.y=t*0.3};return g};
P.coins=(o)=>{const g=new THREE.Group();const n=o.n||12;for(let k=0;k<n;k++){const c=sm_mesh(new THREE.CylinderGeometry(1,1,0.22,16),'#f0c030');c.position.set((k%3-1)*0.15,0.12+k*0.24,(k%2-0.5)*0.15);g.add(c)}g.scale.setScalar(o.s||1);return g};
P.signpost=(o)=>{const g=new THREE.Group();const p=sm_mesh(new THREE.CylinderGeometry(0.15,0.15,5,6),'#6b4a2e');p.position.y=2.5;g.add(p);const b=new THREE.Mesh(new THREE.BoxGeometry(4.4,1.2,0.2),new THREE.MeshBasicMaterial({map:signTex(o.text||'',o.bg||'#f4eee8',o.fg||'#3a3028',256,64)}));b.position.y=4.6;g.add(b);return g};
// =============== OVERLAYS HTML + SUBTÍTULOS SUPERIORES ===============
const ovEl=document.createElement('div');ovEl.id='ov';document.getElementById('wrap').appendChild(ovEl);
function drawOverlays(t,sc){const lt=t-sc.t0;const list=sc.ov||[];let html='';
 list.forEach(o=>{const a=lt-o.t;if(a<0||a>o.d)return;const e=Math.min(1,a/0.22),out=Math.min(1,(o.d-a)/0.2);const op=Math.min(e,out);const sc_=0.82+0.18*Math.min(1,e*1.1)*(1+0.06*Math.sin(Math.min(1,a/0.3)*3.14));
  const pos=o.pos==='low'?'top:1250px':o.pos==='top'?'top:420px':'top:700px';
  if(o.k==='big')html+=`<div class="big" style="${pos};opacity:${op};transform:scale(${sc_})"><div class="num ${o.gold?'gold':''}">${o.text}</div>${o.sub?`<div class="sub">${o.sub}</div>`:''}</div>`;
  else if(o.k==='pill')html+=`<div class="pill ${o.style||'navy'}" style="opacity:${op};transform:translateX(-50%) scale(${sc_})">${o.text}</div>`;
  else if(o.k==='stamp')html+=`<div class="stamp" style="left:${o.x??50}%;top:${o.y??42}%;opacity:${op};transform:translate(-50%,-50%) rotate(${o.r??-8}deg) scale(${0.6+0.4*Math.min(1,e*1.3)})">${o.text}</div>`;
  else if(o.k==='panel')html+=`<div class="panel" style="opacity:${op};transform:translateX(-50%) scale(${sc_})">${(o.rows||[]).map(r=>`<div class="row ${r[1]||''}">${r[0]}</div>`).join('')}</div>`});
 ovEl.innerHTML=html}
const subTop=document.createElement('div');subTop.id='subtop';document.getElementById('wrap').appendChild(subTop);
const xchunks=[];TL.words.forEach(sc=>{let i=0;while(i<sc.length){let n=0,len=0;while(i+n<sc.length&&n<6&&len+sc[i+n][0].length<=30){len+=sc[i+n][0].length+1;n++;if(/[.!?…]$/.test(sc[i+n-1][0]))break}if(n===0)n=1;const grp=sc.slice(i,i+n);xchunks.push(grp);i+=n}});
function drawSubTop(t){let ch=null,ci=0;for(const g of xchunks){const t0=g[0][1],t1=g[g.length-1][2]+0.35;if(t>=t0&&t<t1){ch=g;break}}
 if(!ch){subTop.style.opacity=0;return}
 let cur=0;for(let k=0;k<ch.length;k++)if(t>=ch[k][1])cur=k;
 subTop.style.opacity=1;let html='';for(let k=0;k<=cur;k++){const w=ch[k];const active=k===cur;const isKey=w[3]&&active;html+=`<span class="${active?'act':'old'}${isKey?' box':''}">${w[0]}</span> `}
 subTop.innerHTML=html}
