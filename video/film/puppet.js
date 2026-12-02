// =============== PERSONAJES "MUÑECO EXPRESIVO" (estilo de las referencias) ===============
let SPEAK=false;
const PM=(c,r=0.78)=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:0});
const pmesh=(geo,c,cast=true)=>{const m=new THREE.Mesh(geo,PM(c));m.castShadow=cast;m.receiveShadow=true;return m};
const ROLES={
 engineer:{outfit:'vest',top:'#e8782a',pants:'#4a78b8',helmet:'#f0c030',hair:'#2a1c14',skin:'#e0aa7e'},
 detective:{outfit:'coat',top:'#7a6a52',pants:'#2d2d3a',hat:'fedora',hair:'#2a1c14',skin:'#e8b88a',glasses:true},
 scientist:{outfit:'labcoat',top:'#f4f4f8',pants:'#2d3350',hair:'#d8d8e0',skin:'#efc8a4',glasses:true,tie:'#2a62b8'},
 doctor:{outfit:'labcoat',top:'#f4f6fa',pants:'#3a4a6a',hair:'#1a1410',skin:'#d9a678',steth:true},
 mechanic:{outfit:'overall',top:'#2a62b8',pants:'#2a62b8',cap:'#d9301e',hair:'#2a1c14',skin:'#e0aa7e'},
 banker:{outfit:'suit',top:'#1f2a44',pants:'#1f2a44',tie:'#d9301e',hair:'#222',skin:'#efc8a4',glasses:true},
 thief:{outfit:'dark',top:'#1b1b22',pants:'#15151c',beanie:'#101018',mask:true,hair:'#111',skin:'#e8c4a4'},
 cop:{outfit:'uniform',top:'#1f2a5a',pants:'#14183a',cap:'#14183a',hair:'#222',skin:'#e8c4a4'},
 guard:{outfit:'uniform',top:'#5a6070',pants:'#2a2d3a',cap:'#2a2d3a',hair:'#222',skin:'#d9a678'},
 astronaut:{outfit:'astro',top:'#f4f4f8',pants:'#e8e8f0',helmet2:true,hair:'#2a1c14',skin:'#e8b88a'},
 traveler:{outfit:'casual',top:'#d9822b',pants:'#3a5a8a',cap:'#3aa56b',hair:'#2a1c14',skin:'#e0aa7e'},
 homeowner:{outfit:'casual',top:'#3a9a8a',pants:'#4a4a5a',hair:'#5a3a22',skin:'#efc8a4'},
 woman:{outfit:'dress',top:'#b04a8a',hair:'#3a2418',long:true,skin:'#e8b88a'},
 cooper:{outfit:'suit',top:'#15151c',pants:'#101018',tie:'#050505',hat:'fedora',shades:true,hair:'#2a1c14',skin:'#e8c4a4'},
 pilot:{outfit:'pilot',top:'#f2f2f6',pants:'#1f2a44',cap:'#1f2a44',hair:'#2a1c14',skin:'#e8b88a',tie:'#222'},
 lawyer:{outfit:'suit',top:'#3a3a48',pants:'#3a3a48',tie:'#8a2a2a',hair:'#222',skin:'#d9a678',glasses:true},
 student:{outfit:'casual',top:'#6b4aa5',pants:'#2d3350',hair:'#2a1c14',skin:'#e0aa7e'},
 hood:{outfit:'dark',top:'#1b1d2a',pants:'#14151f',hair:'#0e0e12',skin:'#0e0e12',hooded:true},
 king:{outfit:'suit',top:'#a02030',pants:'#6a1020',crown:true,hair:'#5a3a1a',skin:'#efc8a4'},
 sleeper:{outfit:'casual',top:'#7a8ad8',pants:'#4a5aa8',hair:'#2a1c14',skin:'#efc8a4'},
};
function puppet(o={}){const R={...(ROLES[o.role]||ROLES.homeowner),...o};const g=new THREE.Group();const root=new THREE.Group();g.add(root);const skin=R.skin||'#e8b88a';
 const pelvis=new THREE.Group();pelvis.position.y=1.95;root.add(pelvis);
 const outfit=R.outfit||'casual';const longTop=(outfit==='labcoat'||outfit==='coat');
 // torso
 const tw=outfit==='dress'?0.72:0.78;const torso=pmesh(new THREE.CylinderGeometry(tw*0.92,tw,1.75,20),R.top);torso.scale.set(1.15,1,0.72);torso.position.y=0.95;pelvis.add(torso);
 const shoulders=pmesh(new THREE.SphereGeometry(0.9,18,12),R.top);shoulders.scale.set(1.0,0.34,0.62);shoulders.position.y=1.78;pelvis.add(shoulders);
 if(outfit==='dress'){const sk=pmesh(new THREE.CylinderGeometry(0.75,1.45,2.35,22),R.top);sk.position.y=-0.2;pelvis.add(sk)}
 if(longTop){const co=pmesh(new THREE.CylinderGeometry(0.88,1.02,1.5,20),R.top);co.scale.set(1.15,1,0.74);co.position.y=-0.2;pelvis.add(co);const op=pmesh(new THREE.BoxGeometry(0.1,1.7,0.1),'#d0d0d8',false);op.position.set(0,0.4,0.6);pelvis.add(op)}
 if(outfit==='suit'||outfit==='pilot'||outfit==='coat'){const sh=pmesh(new THREE.BoxGeometry(0.34,1.2,0.06),'#f4f4f8',false);sh.position.set(0,1.1,0.55);pelvis.add(sh)}
 if(R.tie){const t=pmesh(new THREE.BoxGeometry(0.17,0.95,0.06),R.tie,false);t.position.set(0,1.05,0.6);pelvis.add(t)}
 if(outfit==='vest'){for(const x of[-0.4,0.4]){const st=pmesh(new THREE.BoxGeometry(0.16,1.5,0.05),'#f4f4a0',false);st.position.set(x,0.95,0.58);pelvis.add(st)}}
 if(outfit==='overall'){const bi=pmesh(new THREE.BoxGeometry(0.9,0.8,0.06),R.top,false);bi.position.set(0,1.1,0.57);pelvis.add(bi)}
 if(R.steth){const st=pmesh(new THREE.TorusGeometry(0.4,0.04,6,14),'#333',false);st.position.set(0,1.35,0.5);st.rotation.x=0.2;pelvis.add(st)}
 // cabeza
 const neck=pmesh(new THREE.CylinderGeometry(0.2,0.24,0.3,10),skin);neck.position.y=2.0;pelvis.add(neck);
 const head=new THREE.Group();head.position.y=2.75;pelvis.add(head);
 const hd=pmesh(new THREE.SphereGeometry(0.66,24,18),skin);hd.scale.set(0.98,1.05,0.96);head.add(hd);
 for(const s of[-1,1]){const ear=pmesh(new THREE.SphereGeometry(0.13,8,6),skin);ear.position.set(s*0.64,-0.02,0);ear.scale.set(0.5,1,0.8);head.add(ear)}
 const eyes=[],pup=[];for(const s of[-1,1]){const e=pmesh(new THREE.SphereGeometry(0.17,14,10),'#ffffff',false);e.scale.set(1,1.1,0.55);e.position.set(s*0.26,0.1,0.56);head.add(e);const p=pmesh(new THREE.SphereGeometry(0.085,10,8),'#1a1410',false);p.position.set(0,0,0.1);e.add(p);eyes.push(e);pup.push(p)}
 const brows=[];for(const s of[-1,1]){const b=pmesh(new THREE.BoxGeometry(0.3,0.06,0.05),R.hair||'#222',false);b.position.set(s*0.27,0.37,0.58);head.add(b);brows.push(b)}
 const nose=pmesh(new THREE.SphereGeometry(0.1,8,6),skin,false);nose.scale.set(0.9,1.1,1.1);nose.position.set(0,-0.02,0.64);head.add(nose);
 const mouthG=new THREE.Group();mouthG.position.set(0,-0.3,0.58);head.add(mouthG);const mo=new THREE.Mesh(new THREE.CircleGeometry(0.16,16),new THREE.MeshBasicMaterial({color:'#3a0f10'}));mouthG.add(mo);const lip=pmesh(new THREE.TorusGeometry(0.16,0.022,6,14,Math.PI),'#7a3030',false);lip.rotation.z=Math.PI;lip.position.y=0.0;mouthG.add(lip);
 if(R.glasses){for(const s of[-1,1]){const r=pmesh(new THREE.TorusGeometry(0.22,0.03,6,16),'#1a1a1a',false);r.position.set(s*0.26,0.1,0.64);head.add(r)}const br=pmesh(new THREE.BoxGeometry(0.1,0.03,0.03),'#1a1a1a',false);br.position.set(0,0.12,0.66);head.add(br)}
 if(R.shades){const sh=pmesh(new THREE.BoxGeometry(0.78,0.2,0.1),'#050505',false);sh.position.set(0,0.1,0.64);head.add(sh)}
 if(R.mask){const mk=pmesh(new THREE.BoxGeometry(0.9,0.5,0.12),'#050505',false);mk.position.set(0,-0.15,0.58);head.add(mk)}
 // pelo y sombreros
 const hairC=R.hair||'#2a1c14';
 if(R.hooded){const hd2=pmesh(new THREE.SphereGeometry(0.74,18,12,0,Math.PI*2,0,Math.PI*0.72),R.top);hd2.position.y=0.05;hd2.rotation.x=-0.15;head.add(hd2)}
 else if(R.long){const hr=pmesh(new THREE.SphereGeometry(0.72,18,12),hairC);hr.scale.set(1,1.1,0.9);hr.position.set(0,0.05,-0.2);head.add(hr)}
 else if(!R.bald&&!R.helmet&&!R.helmet2&&!R.crown&&!R.cap&&!R.hat&&!R.beanie){const hr=pmesh(new THREE.SphereGeometry(0.69,18,12,0,Math.PI*2,0,Math.PI*0.52),hairC);hr.position.y=0.02;hr.rotation.x=-0.2;head.add(hr)}
 if(R.helmet){const hm=pmesh(new THREE.SphereGeometry(0.72,16,10,0,Math.PI*2,0,Math.PI*0.5),R.helmet);hm.position.y=0.1;head.add(hm);const br=pmesh(new THREE.CylinderGeometry(0.76,0.76,0.06,18),R.helmet);br.position.y=0.12;head.add(br)}
 if(R.helmet2){const gl=new THREE.Mesh(new THREE.SphereGeometry(0.95,18,14),new THREE.MeshStandardMaterial({color:'#bfe8ff',transparent:true,opacity:0.28,roughness:0.2}));head.add(gl);const bp=pmesh(new THREE.BoxGeometry(1.1,1.4,0.5),'#d8dde6');bp.position.set(0,-1.6,-0.6);head.add(bp)}
 if(R.cap){const cp=pmesh(new THREE.CylinderGeometry(0.58,0.64,0.3,16),R.cap);cp.position.y=0.55;head.add(cp);const vs=pmesh(new THREE.BoxGeometry(0.7,0.05,0.4),R.cap);vs.position.set(0,0.42,0.6);head.add(vs)}
 if(R.beanie){const bn=pmesh(new THREE.SphereGeometry(0.7,14,10,0,Math.PI*2,0,Math.PI*0.5),R.beanie);bn.position.y=0.1;head.add(bn)}
 if(R.crown){const cr=pmesh(new THREE.CylinderGeometry(0.5,0.42,0.35,5),'#f0c030');cr.position.y=0.78;head.add(cr)}
 if(R.hat==='fedora'){const br=pmesh(new THREE.CylinderGeometry(0.95,0.95,0.06,20),'#2a2a30');br.position.y=0.55;head.add(br);const cr=pmesh(new THREE.CylinderGeometry(0.5,0.58,0.5,16),'#2a2a30');cr.position.y=0.82;head.add(cr);const bd=pmesh(new THREE.CylinderGeometry(0.59,0.59,0.1,16),'#a33');bd.position.y=0.64;head.add(bd)}
 // brazos
 const arms=[];for(const s of[-1,1]){const sh=new THREE.Group();sh.position.set(s*0.98,1.72,0);pelvis.add(sh);const ball=pmesh(new THREE.SphereGeometry(0.27,12,10),R.top);sh.add(ball);const ua=pmesh(new THREE.CapsuleGeometry(0.2,0.7,6,10),R.top);ua.position.y=-0.5;sh.add(ua);const el=new THREE.Group();el.position.y=-0.95;sh.add(el);const ej=pmesh(new THREE.SphereGeometry(0.2,10,8),R.top);el.add(ej);const fa=pmesh(new THREE.CapsuleGeometry(0.17,0.62,6,10),(outfit==='labcoat'||outfit==='coat'||outfit==='suit')?R.top:skin);fa.position.y=-0.48;el.add(fa);const hand=pmesh(new THREE.SphereGeometry(0.2,10,8),skin);hand.position.y=-0.98;el.add(hand);arms.push({sh,el,hand})}
 // piernas
 const legs=[];for(const s of[-1,1]){const hip=new THREE.Group();hip.position.set(s*0.3,0,0);pelvis.add(hip);if(outfit!=='dress'){const th=pmesh(new THREE.CapsuleGeometry(0.25,0.75,6,10),R.pants);th.position.y=-0.55;hip.add(th);const kn=new THREE.Group();kn.position.y=-1.0;hip.add(kn);const sh=pmesh(new THREE.CapsuleGeometry(0.22,0.7,6,10),R.pants);sh.position.y=-0.5;kn.add(sh);const shoe=pmesh(new THREE.BoxGeometry(0.46,0.28,0.85),'#15151a');shoe.position.set(0,-1.05,0.18);kn.add(shoe);legs.push({hip,kn})}else{const sh=pmesh(new THREE.BoxGeometry(0.4,0.26,0.8),'#2a1a1a');sh.position.set(s*0.3,-1.9,0.15);pelvis.add(sh);legs.push({hip,kn:new THREE.Group()})}}
 if(o.tool==='shovel'){const tg=new THREE.Group();const st=pmesh(new THREE.CylinderGeometry(0.06,0.06,3.0,6),'#8a6a3a',false);st.position.y=-0.6;tg.add(st);const bl=pmesh(new THREE.BoxGeometry(0.6,0.7,0.08),'#9aa0ac',false);bl.position.y=-2.2;tg.add(bl);tg.rotation.x=0.5;arms[1].hand.add(tg)}
 if(o.tool==='sack'){const sk=pmesh(new THREE.SphereGeometry(0.75,10,8),'#8a8f9c',false);sk.scale.set(1.1,1,0.9);sk.position.set(0,-0.3,0.5);arms[0].hand.add(sk);const sk2=sk.clone();arms[1].hand.add(sk2);sk.visible=false}
 if(o.tool==='glass'){const gl=new THREE.Mesh(new THREE.CylinderGeometry(0.28,0.24,0.75,14),new THREE.MeshStandardMaterial({color:'#bfe6ff',transparent:true,opacity:0.6}));gl.position.set(0,-0.35,0.25);arms[1].hand.add(gl)}
 // cartel
 let sign=null;if(o.hold){sign=new THREE.Group();const bd=pmesh(new THREE.BoxGeometry(2.4,1.35,0.1),'#f6f2e6');sign.add(bd);const tx=new THREE.Mesh(new THREE.PlaneGeometry(2.25,1.15),new THREE.MeshBasicMaterial({map:tex((c,w,h)=>{c.fillStyle='#f6f2e6';c.fillRect(0,0,w,h);c.strokeStyle='#2a2230';c.lineWidth=8;c.strokeRect(8,8,w-16,h-16);c.fillStyle='#1c1424';c.textAlign='center';c.textBaseline='middle';const words=String(o.hold).toUpperCase().split(' ');const lines=[];let cur='';words.forEach(wd=>{if((cur+' '+wd).trim().length>11&&cur){lines.push(cur);cur=wd}else cur=(cur+' '+wd).trim()});lines.push(cur);const fs=lines.length>2?52:lines.length>1?64:78;c.font='900 '+fs+'px Inter,sans-serif';lines.forEach((l,i)=>c.fillText(l,w/2,h/2+(i-(lines.length-1)/2)*(fs+8)))},512,300),transparent:false}));tx.position.z=0.06;sign.add(tx);sign.position.set(0,1.1,0.95);pelvis.add(sign)}
 const sc=o.s||1;g.scale.setScalar(sc);
 const act=o.act||'idle';const phase=(o.seed||0)*1.7;
 const ease=(lt,d=0.5)=>sm(lt/d);
 g.userData.upd=(lt,t)=>{const e=ease(lt,0.45);const sp=SPEAK&&(o.talk!==false);const w=t*2.0+phase;let L=[0.05,-0.1,-0.12],Rr=[0.05,0.1,-0.12],hy=0,hx=0,tilt=0,brow=0,smile=0.35,open=sp?0.12+0.3*Math.abs(Math.sin(t*13+phase)):0.03,hop=0,lean=0,walk=0,look=[0,0],bodyY=0;const sway=Math.sin(w)*0.05;
  switch(act){
   case 'talk':Rr=[-0.5+Math.sin(t*2.2+phase)*0.35,0.4,-0.9+Math.sin(t*3.1)*0.3];L=[-0.3,-0.35,-0.6+Math.sin(t*2.7+1)*0.25];hy=Math.sin(t*0.9+phase)*0.25;break;
   case 'present':Rr=[-0.6,0.85,-0.55+sway];L=[-0.6,-0.85,-0.55-sway];hy=Math.sin(t*0.7)*0.2;smile=0.6;break;
   case 'point':Rr=[-1.5*e+0.05*(1-e),0.3*e,-0.12];L=[0.05,-0.12,-0.12];hy=-0.35*e;smile=0.4;break;
   case 'hold':Rr=[-0.95*e,0.12,-1.35*e];L=[-0.95*e,-0.12,-1.35*e];smile=0.5;hy=Math.sin(t*0.8)*0.12;break;
   case 'shock':Rr=[-1.55*e,0.3*e,-1.95*e];L=[-1.55*e,-0.3*e,-1.95*e];brow=0.9*e;open=0.5*e+open*0.3;smile=-0.2;hx=-0.18*e;lean=-0.12*e;hop=Math.max(0,0.15*Math.sin(lt*9))*(lt<0.4?1:0);break;
   case 'think':Rr=[-1.25*e,0.05,-2.3*e];L=[-0.3*e,-0.25,-1.2*e];brow=-0.35;hy=0.3;tilt=0.1;smile=0;look=[0.3,0.3];break;
   case 'cheer':Rr=[-2.7*e,0.35,-0.15];L=[-2.7*e,-0.35,-0.15];smile=0.9;open=0.45;hop=Math.abs(Math.sin(t*7+phase))*0.35;break;
   case 'wave':Rr=[-2.6*e,0.5+Math.sin(t*8)*0.35,-0.3];smile=0.9;hy=-0.15;open=sp?open:0.15;break;
   case 'shrug':Rr=[-0.3,0.65,-1.5];L=[-0.3,-0.65,-1.5];tilt=0.14;smile=0;brow=0.3;bodyY=0.05;break;
   case 'sad':Rr=[0.1,0.1,-0.1];L=[0.1,-0.1,-0.1];hx=0.3*e;brow=-0.6;smile=-0.7;open=0.03;lean=0.08;break;
   case 'worry':Rr=[-1.3*e,0.1,-2.1*e];L=[-1.1*e,-0.1,-2.0*e];brow=-0.6;smile=-0.5;hx=0.1;break;
   case 'count':Rr=[-2.2*e,0.25,-0.3];smile=0.6;hy=-0.2;break;
   case 'clap':Rr=[-1.1,0.1+0.1*Math.sin(t*10),-1.2];L=[-1.1,-0.1-0.1*Math.sin(t*10),-1.2];smile=0.9;break;
   case 'dig':Rr=[-0.8+Math.sin(t*5+phase)*0.7,0.1,-0.7];L=[-0.8+Math.sin(t*5+phase)*0.7,-0.1,-0.7];lean=0.25+0.12*Math.sin(t*5+phase);hx=0.2;smile=0;break;
   case 'carry':Rr=[-1.2,0.25,-1.1];L=[-1.2,-0.25,-1.1];lean=-0.1;smile=0;break;
   case 'walk':walk=1;break;
   case 'run':walk=1.6;break;
   case 'hic':{const H=HIC(lt+phase,1.9);Rr=[-1.0,0.25,-1.75];L=[0.05,-0.15,-0.2];hx=-0.35*H.j;bodyY=0.22*H.j;brow=0.8*H.j;open=0.05+0.5*H.j;smile=0.05;tilt=0.05*H.j;break}
   case 'drink':Rr=[-1.75*e,0.15,-2.35*e];L=[0.05,-0.12,-0.12];hx=-0.3*e;smile=0.2;open=0.02;break;
   case 'sleep':hx=0.2;smile=0;open=0.02;break;
   default:Rr=[0.05,0.1+sway,-0.12];L=[0.05,-0.1-sway,-0.12];hy=Math.sin(t*0.6+phase)*0.3;
  }
  if(o.look){const tx=o.look[0]-g.position.x,tz=o.look[2]-g.position.z;hy+=clamp(Math.atan2(tx,tz)-g.rotation.y,-0.9,0.9)*0.7}
  // caminar
  if(walk){const ph=t*(6*walk);arms[0].sh.rotation.x=Math.sin(ph)*0.7;arms[1].sh.rotation.x=-Math.sin(ph)*0.7;arms[0].sh.rotation.z=-0.1;arms[1].sh.rotation.z=0.1;arms[0].el.rotation.x=-0.3;arms[1].el.rotation.x=-0.3;legs[0].hip.rotation.x=-Math.sin(ph)*0.6;legs[1].hip.rotation.x=Math.sin(ph)*0.6;legs[0].kn.rotation.x=Math.max(0,Math.sin(ph))*0.8;legs[1].kn.rotation.x=Math.max(0,-Math.sin(ph))*0.8;pelvis.position.y=1.95+Math.abs(Math.sin(ph))*0.1;if(o.walkTo){const u=sm(lt/(o.walkDur||4));g.position.x=lerp(o.walkFrom[0],o.walkTo[0],u);g.position.z=lerp(o.walkFrom[2],o.walkTo[2],u)}}
  else{arms[0].sh.rotation.set(L[0],0,L[1]);arms[0].el.rotation.x=L[2];arms[1].sh.rotation.set(Rr[0],0,Rr[1]);arms[1].el.rotation.x=Rr[2];legs.forEach(l=>{l.hip.rotation.x=0;l.kn.rotation.x=0});pelvis.position.y=1.95+hop+bodyY+Math.sin(w)*0.018}
  // brazos: izquierdo corresponde a x negativo
  head.rotation.set(hx+Math.sin(t*0.7+phase)*0.03,hy,tilt);pelvis.rotation.x=lean;
  const bl=((t*0.31+phase)%1);const bk=bl<0.045?1-Math.abs(bl-0.0225)/0.0225:0;eyes.forEach(ee=>ee.scale.y=1.1*(1-0.9*bk));pup.forEach(p=>p.position.set(look[0]*0.07,look[1]*0.05,0.1));
  brows[0].position.y=0.37+brow*0.09;brows[1].position.y=0.37+brow*0.09;brows[0].rotation.z=-brow*0.35*(brow<0?-1:1)*0+(brow<0?0.3:-0.2)*Math.abs(brow);brows[1].rotation.z=(brow<0?-0.3:0.2)*Math.abs(brow);
  mo.scale.set(1,Math.max(0.1,open*2.2),1);lip.rotation.z=smile>=0?Math.PI:0;lip.scale.set(1,Math.abs(smile)+0.15,1);lip.position.y=smile>=0?-0.02:-0.1;
  if(sign){sign.position.set(0,1.15+hop,0.95);sign.visible=true}};
 return g}
P.puppet=(o)=>puppet(o);
// personajes antiguos -> muñecos expresivos
{const ro={hood:'hood',thief:'thief',cop:'cop',cooper:'cooper'};
 for(const k of Object.keys(ro)){const old=P[k];P[k]=(o={})=>{const g=puppet({role:o.role||ro[k],act:o.act||'idle',seed:o.seed||1,hold:o.hold,talk:o.talk,look:o.look,walkFrom:o.walkFrom,walkTo:o.walkTo,walkDur:o.walkDur});const sc=(o.s||1)*0.62;g.scale.multiplyScalar(sc);return g}}
 const rl=['homeowner','woman','student','traveler','banker','engineer'];
 P.person=(o={})=>{const g=puppet({role:o.role||rl[(o.seed||0)%rl.length],act:o.act||'idle',seed:o.seed||0,hold:o.hold,talk:o.talk});g.scale.multiplyScalar((o.s||1)*0.62);return g}}
function makeHero(H){const hp=puppet({...H,hold:H.hold||null});hp.traverse(m=>{if(m.isMesh)m.castShadow=false});return hp}
