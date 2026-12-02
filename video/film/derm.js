// ===== dermatología: acantosis nigricans =====
const _mix=(a,b,u)=>{const A=new THREE.Color(a),B=new THREE.Color(b);return A.lerp(B,Math.max(0,Math.min(1,u)))};
// busto visto desde atrás con mancha en la nuca (o.patch 0..1 ; o.auto: se oscurece con el tiempo ; o.scrub: esponja frotando)
P.napeman=(o)=>{const g=new THREE.Group();const skin=o.skin||'#d4a07a';const top=o.top||'#3a7ac8';
 const sh=sm_mesh(new THREE.SphereGeometry(3.6,24,14),top);sh.scale.set(1.15,0.5,0.75);sh.position.y=-1.7;g.add(sh);
 const body=sm_mesh(new THREE.CylinderGeometry(3.2,3.6,3,22),top);body.scale.set(1.1,1,0.7);body.position.y=-3.3;g.add(body);
 const neck=sm_mesh(new THREE.CylinderGeometry(1.05,1.25,3.4,28),skin);neck.position.y=1.2;g.add(neck);
 const head=new THREE.Group();head.position.y=4.5;g.add(head);
 const hd=sm_mesh(new THREE.SphereGeometry(2.1,28,20),skin);hd.scale.set(0.95,1.08,0.98);head.add(hd);
 for(const s of[-1,1]){const e=sm_mesh(new THREE.SphereGeometry(0.4,10,8),skin);e.position.set(s*2.0,-0.1,-0.1);e.scale.set(0.5,1,0.8);head.add(e)}
 const hr=sm_mesh(new THREE.SphereGeometry(2.2,28,16,0,Math.PI*2,0,Math.PI*0.5),o.hair||'#2a1c14');hr.scale.set(0.97,1.08,1.0);hr.position.y=0.1;head.add(hr);
 // mancha: textura aterciopelada alrededor de la nuca
 const pt=tex((c,w,h)=>{c.clearRect(0,0,w,h);for(let i=0;i<70;i++){const x=w*(0.12+0.76*rnd(i*3+1)),y=h*(0.12+0.76*rnd(i*5+2));const dx=(x-w/2)/(w*0.42),dy=(y-h/2)/(h*0.42);const e=dx*dx+dy*dy;if(e>1.05)continue;const r=16+rnd(i*7)*30;const gr=c.createRadialGradient(x,y,2,x,y,r);const a=0.55*(1.2-e);gr.addColorStop(0,'rgba(38,19,11,'+a+')');gr.addColorStop(1,'rgba(38,19,11,0)');c.fillStyle=gr;c.beginPath();c.arc(x,y,r,0,6.3);c.fill()}
 const g2=c.createRadialGradient(w/2,h/2,5,w/2,h/2,w*0.42);g2.addColorStop(0,'rgba(44,22,13,0.8)');g2.addColorStop(0.7,'rgba(52,28,18,0.55)');g2.addColorStop(1,'rgba(52,28,18,0)');c.fillStyle=g2;c.fillRect(0,0,w,h);
 c.strokeStyle='rgba(20,9,4,0.28)';c.lineWidth=1.6;for(let i=0;i<34;i++){c.beginPath();c.moveTo(0,i*h/34);c.bezierCurveTo(w*0.3,i*h/34+6,w*0.7,i*h/34-6,w,i*h/34);c.stroke()}},256,256);
 const pm=new THREE.MeshStandardMaterial({map:pt,transparent:true,opacity:0,roughness:1,depthWrite:false});
 const patch=new THREE.Mesh(new THREE.CylinderGeometry(1.07,1.27,2.9,32,1,true,-1.5,3.0),pm);patch.position.y=1.15;g.add(patch);

 const sp=sm_mesh(new THREE.BoxGeometry(1.6,0.7,1.1),'#f0d040');sp.visible=false;g.add(sp);
 const ring=new THREE.Mesh(new THREE.TorusGeometry(1.7,0.07,8,40),new THREE.MeshBasicMaterial({color:'#ffd23a',transparent:true,opacity:0}));ring.position.set(0,1.2,1.5);g.add(ring);
 g.userData.upd=(lt,t)=>{let u=o.patch!==undefined?o.patch:(o.pa!==undefined?o.pa+(o.pb-o.pa)*Math.min(1,Math.max(0,lt/(o.dur||4))):0);pm.opacity=Math.max(0,Math.min(1,u*1.4));
  if(o.scrub){sp.visible=true;sp.position.set(Math.sin(t*9)*0.7,1.2+Math.sin(t*5)*0.3,1.35);sp.rotation.z=Math.sin(t*9)*0.4}
  if(o.ring){ring.material.opacity=0.55+0.4*Math.sin(t*4);ring.scale.setScalar(1+0.08*Math.sin(t*4))}
  head.rotation.y=Math.sin(t*0.6)*0.06;if(o.spin!==false)g.rotation.y=(o.rot||0)+Math.sin(t*0.35)*(o.sw||0.35)};
 g.scale.setScalar(o.s||1);return g};
// sección de piel: capas de células que se engrosan y oscurecen; insulina cae desde arriba; melanocitos sueltan melanina
P.skincells=(o)=>{const g=new THREE.Group();const NX=7,NZ=3,NL=6;const cells=[];
 const derm=sm_mesh(new THREE.BoxGeometry(15,3,6.4),'#d98a7e');derm.position.set(0,-2.2,0);g.add(derm);
 for(let l=0;l<NL;l++)for(let i=0;i<NX;i++)for(let k=0;k<NZ;k++){const c=sm_mesh(new THREE.BoxGeometry(1.95,0.95,1.95),'#eab494');c.position.set((i-(NX-1)/2)*2.05,l*1.0,(k-1)*2.05);g.add(c);cells.push([c,l])}
 const mel=[];for(let i=0;i<3;i++){const m=sm_mesh(new THREE.IcosahedronGeometry(0.85,1),'#3b2216');m.position.set((i-1)*4.6,-0.45,2.4);g.add(m);mel.push(m)}
 const ins=[];for(let i=0;i<22;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(0.28,8,6),new THREE.MeshBasicMaterial({color:'#b06aff'}));g.add(m);ins.push(m)}
 const mp=[];for(let i=0;i<24;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(0.17,6,5),new THREE.MeshBasicMaterial({color:'#5a3220'}));g.add(m);mp.push(m)}
 g.userData.upd=(lt,t)=>{const d=o.dur||5;const u=sm(lt/d);const L0=o.l0||2,L1=o.l1||6;const nl=L0+(L1-L0)*u;const dk=(o.d0||0)+((o.d1===undefined?1:o.d1)-(o.d0||0))*u;
  cells.forEach(([c,l])=>{c.visible=l<Math.ceil(nl-0.001);const gr=Math.max(0,Math.min(1,nl-l));c.scale.y=c.visible?Math.max(0.05,gr):0.001;c.position.y=l*1.0+0.475*c.scale.y-0.45+0.45;c.material.color.copy(_mix('#eab494','#3a1e12',Math.min(1,dk*1.4)*(0.7+0.3*(l/NL))))});
  ins.forEach((m,i)=>{const on=o.ins!==false;const p=((t*0.45+i/ins.length)%1);m.visible=on;m.position.set(Math.sin(i*2.7)*6.4,9-p*(9-(L0+(L1-L0)*u)),Math.cos(i*1.9)*2.6);m.scale.setScalar(1+0.25*Math.sin(t*6+i))});
  mel.forEach((m,i)=>{const s=1+(o.mel?0.5*u:0)+0.1*Math.sin(t*3+i);m.scale.setScalar(s);m.material.color.set(o.mel?_mix('#6a4128','#1a0c06',u):'#6a4128')});
  mp.forEach((m,i)=>{m.visible=!!o.mel&&u>0.15;const p=((t*0.5+i/mp.length)%1);const mi=i%3;m.position.set((mi-1)*4.6+Math.sin(i*3)*0.9,-0.4+p*(L0+(L1-L0)*u+0.4),2.4-Math.cos(i)*1.5)})};
 g.scale.setScalar(o.s||1);return g};
// célula con receptor (puerta) y llaves de insulina. mode:'ok' abre y entra glucosa; 'resist' rebotan
P.celllock=(o)=>{const g=new THREE.Group();const ok=(o.mode||'ok')==='ok';
 const cell=sm_mesh(new THREE.SphereGeometry(4.2,24,16),'#f2a6a0');cell.scale.set(1.5,1,0.9);g.add(cell);
 const nu=sm_mesh(new THREE.SphereGeometry(1.3,12,10),'#8a5ac8');nu.position.set(0,0,-1.2);g.add(nu);
 const frame=sm_mesh(new THREE.BoxGeometry(2.6,3.4,0.5),'#f4efe6');frame.position.set(0,0,3.6);g.add(frame);
 const door=sm_mesh(new THREE.BoxGeometry(2.1,3.0,0.3),ok?'#e0443c':'#c0262d');door.position.set(0,0,3.95);g.add(door);
 const hole=sm_mesh(new THREE.CylinderGeometry(0.22,0.22,0.35,10),'#2a1a1a');hole.rotation.x=Math.PI/2;hole.position.set(0,0,4.15);g.add(hole);
 const keys=[];for(let i=0;i<5;i++){const k=new THREE.Group();const hd=new THREE.Mesh(new THREE.SphereGeometry(0.42,10,8),new THREE.MeshBasicMaterial({color:'#b06aff'}));const sh=new THREE.Mesh(new THREE.BoxGeometry(0.16,0.16,0.9),new THREE.MeshBasicMaterial({color:'#b06aff'}));sh.position.z=-0.6;k.add(hd,sh);g.add(k);keys.push(k)}
 const glu=[];for(let i=0;i<10;i++){const m=sm_mesh(new THREE.BoxGeometry(0.55,0.55,0.55),'#ffd23a');g.add(m);glu.push(m)}
 g.userData.upd=(lt,t)=>{const open=ok?sm((lt-1.2)/0.8):0;door.position.x=open*1.9;door.material.color.set(ok?_mix('#e0443c','#3aa56b',open):'#c0262d');
  keys.forEach((k,i)=>{const p=((t*0.35+i/5)%1);if(ok){k.position.set(Math.sin(i*2)*3,6.5-p*3,6-p*(2.0)-p*p*1);k.position.z=9-p*5;k.position.y=(1-p)*(3+i%2*2);k.position.x=(1-p)*(i-2)*1.4;k.visible=true}
   else{const b=Math.abs(Math.sin(t*3+i));k.position.set((i-2)*1.6,2.5-i%2*3+b*1.2,5.6+b*2.6);k.visible=true}k.lookAt(0,0,0)});
  glu.forEach((m,i)=>{const p=((t*0.4+i/10)%1);if(ok){m.visible=open>0.6;const q=p;m.position.set((i%3-1)*0.6,(i%4-1.5)*0.7,5+(-q)*7);m.scale.setScalar(Math.max(0.1,1-q*0.6))}else{m.visible=true;m.position.set(((i%5)-2)*1.5,-4.4+Math.floor(i/5)*0.6+0.28,7+Math.sin(i)*0.6);m.scale.setScalar(1)}});
  cell.scale.x=1.5+0.02*Math.sin(t*2);};
 g.scale.setScalar(o.s||1);return g};
P.pancreas=(o)=>{const g=new THREE.Group();const col='#f0a85a';
 for(let i=0;i<5;i++){const m=sm_mesh(new THREE.SphereGeometry(1.6-Math.abs(i-2)*0.2,14,10),col);m.position.set((i-2)*1.8,Math.sin(i*0.9)*0.5,0);m.scale.set(1.2,0.9,0.9);g.add(m)}
 const dots=[];const N=o.n||26;for(let i=0;i<N;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(0.26,8,6),new THREE.MeshBasicMaterial({color:'#b06aff'}));g.add(m);dots.push(m)}
 g.userData.upd=(lt,t)=>{const rate=o.rate||1;const base=o.big?1:0;const gr=1+0.06*Math.sin(t*(3*rate));g.scale.setScalar((o.s||1)*gr);
  dots.forEach((m,i)=>{const act=i<Math.floor(N*Math.min(1,0.25+(o.big?0.75:0)*sm(lt/2)));m.visible=act;const p=((t*0.5*rate+i/N)%1);m.position.set(Math.sin(i*2.4)*5*p,1.5+p*8,Math.cos(i*1.7)*2*p);m.scale.setScalar(1.2-p*0.6)})};
 g.scale.setScalar(o.s||1);return g};
