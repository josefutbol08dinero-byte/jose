// =============== LOOKS (iluminación / gradación) ===============
const LOOKS={
 day:{top:'#3f9be8',bot:'#d6efff',fog:'#d6efff',fn:80,ff:380,sun:['#fff1d6',2.7,[40,70,30]],hemi:['#cfe8ff','#8a6a4a',1.6],rim:0.9,bloom:0.2,grade:['#2a7fa8','#ffb060'],water:'#1f8fd0'},
 golden:{top:'#4a74c0',bot:'#ffc08a',fog:'#ffc896',fn:60,ff:320,sun:['#ffc890',2.5,[-55,30,25]],hemi:['#ffd9b0','#7a5a4a',1.3],rim:1.2,bloom:0.32,grade:['#2a5a8f','#ff8a3a'],water:'#2a7fb8'},
 dusk:{top:'#1f2a66',bot:'#ff7f5a',fog:'#b8686a',fn:40,ff:280,sun:['#ff9a70',1.7,[-60,16,10]],hemi:['#8a90d0','#4a3a50',1.0],rim:1.3,bloom:0.4,grade:['#1a2a6a','#ff7a40'],water:'#2a4a8a'},
 night:{top:'#02050e',bot:'#17274f',fog:'#0c1530',fn:30,ff:220,sun:['#9fb5ff',1.1,[30,50,20]],hemi:['#5a6ea8','#1a1a2a',0.95],rim:1.7,bloom:0.5,grade:['#0a2a5a','#2a1a4a'],water:'#0d2a58'},
 storm:{top:'#1c232e',bot:'#5c6876',fog:'#4d5866',fn:25,ff:190,sun:['#b8c8e8',1.1,[10,50,20]],hemi:['#8a98b0','#2a2f38',1.1],rim:1.0,bloom:0.22,grade:['#1a3a4a','#4a5a6a'],water:'#1d4a6a'},
 space:{top:'#000003',bot:'#020512',fog:null,fn:0,ff:0,sun:['#fff6e8',2.0,[60,30,40]],hemi:['#2a3a6a','#000000',0.4],rim:1.6,bloom:0.5,grade:['#050a20','#20102a'],water:'#000'},
 mist:{top:'#5f8078',bot:'#c8d8d0',fog:'#b4c6bf',fn:20,ff:150,sun:['#fff6e0',1.8,[30,40,30]],hemi:['#dff0e8','#5a6a50',1.5],rim:0.8,bloom:0.3,grade:['#2a6a6a','#d8b070'],water:'#2f5a4f'},
 lab:{top:'#171c2b',bot:'#2a3045',fog:'#171c2b',fn:50,ff:160,sun:['#fff0d0',1.4,[10,30,20]],hemi:['#e8eeff','#3a3030',1.5],rim:1.2,bloom:0.4,grade:['#1a2a5a','#ff9a4a'],water:'#000'},
 jungle:{top:'#4fae8a',bot:'#d8f0c8',fog:'#cfe8bf',fn:30,ff:200,sun:['#fff0c8',2.4,[30,60,20]],hemi:['#d8f0d0','#4a5a30',1.5],rim:1.0,bloom:0.3,grade:['#2a7a5a','#ffb060'],water:'#2a8aa0'},
 red:{top:'#3a0f0f',bot:'#ff6a2a',fog:'#8a3a22',fn:30,ff:220,sun:['#ff9a60',2.0,[-30,40,20]],hemi:['#ff9a70','#3a1a10',1.0],rim:1.2,bloom:0.5,grade:['#5a1a1a','#ff8a30'],water:'#3a1a1a'},
};
const gradCache={};
function gradBg(top,bot){const k=top+bot;if(!gradCache[k]){const t=tex((c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,top);g.addColorStop(0.55,bot);g.addColorStop(1,bot);c.fillStyle=g;c.fillRect(0,0,w,h)},4,256);gradCache[k]=t}return gradCache[k]}
function clouds(g,n,y,spread,col,z0=-120){const arr=[];for(let k=0;k<n;k++){const c=cloud(0,0,0,2+rnd(k)*3);c.children.forEach(m=>m.material.color.set(col||'#d9e3ef'));c.position.set((rnd(k*3)-.5)*spread,y+rnd(k*5)*20,z0-rnd(k*7)*160);g.add(c);arr.push(c)}return arr}
// =============== ENVS ===============
const ENV={};
ENV.ocean=(g,L,o)=>{const geo=new THREE.PlaneGeometry(500,500,110,110);geo.rotateX(-Math.PI/2);const w=new THREE.Mesh(geo,new THREE.MeshToonMaterial({color:o.water||L.water,gradientMap:grad}));w.receiveShadow=true;g.add(w);const pos=geo.attributes.position;const amp=o.amp||0.6;
 if(o.clouds!==false)clouds(g,10,40,500,L===LOOKS.night?'#26324f':L===LOOKS.storm?'#3d4652':'#dbe5f0');if(o.stars)g.add(stars(400,380));
 if(o.moon){const m=sunDisc(g,-60,70,-250,10,'#f4f1d0');}if(o.sun){sunDisc(g,50,40,-300,o.sun===true?14:o.sun,'#fff2b0')}
 return (lt,t)=>{for(let i=0;i<pos.count;i++){const x=pos.getX(i),z=pos.getZ(i);pos.setY(i,Math.sin(x*0.12+t*1.2)*amp+Math.sin(z*0.17+t*0.9)*amp*0.7+Math.sin((x+z)*0.3+t*2)*amp*0.25)}pos.needsUpdate=true;geo.computeVertexNormals()}};
ENV.desert=(g,L,o)=>{const dunes=terrain(600,90,(x,z)=>{const r=Math.hypot(x,z);const f=smoothstep(12,50,r);return (Math.sin(x*0.03)*4+Math.cos(z*0.045)*3+Math.sin((x+z)*0.07)*1.6)*f},o.sand||'#e3b96d');g.add(dunes);
 for(let k=0;k<10;k++){const r=P.rock({s:1+rnd(k)*2,seed:k,col:'#b08f60'});r.position.set((rnd(k*3)-.5)*160,0,-20-rnd(k*5)*90);g.add(r)}for(let k=0;k<(o.cactus??6);k++){const c=P.cactus({s:1+rnd(k)});c.position.set((rnd(k*7)-.5)*60,0,-10-rnd(k*9)*50);g.add(c)}
 if(o.sun!==false)sunDisc(g,-20,50,-300,16,'#fff2b0');if(o.stars)g.add(stars(400,380));g.userData.hz=1;return null};
ENV.city=(g,L,o)=>{const fl=terrain(500,2,()=>0,o.floor||'#b9ad98');g.add(fl);for(let k=0;k<(o.n??26);k++){const a=rnd(k)*6.28,r=(o.r0??28)+rnd(k*3)*34;const h=P.house({w:5+rnd(k*5)*4,d:5+rnd(k*7)*4,h:4+rnd(k*9)*4,col:['#d9a074','#e2c08a','#cf8f68','#e8d8b0'][k%4]});h.position.set(Math.cos(a)*r,0,Math.sin(a)*r-10);h.rotation.y=-a;g.add(h)}
 const cl=P.columns({n:5});cl.position.set(-6.4,0,-18);g.add(cl);if(o.volcano!==false){const v=P.volcano({erupt:o.erupt,s:1.5,col:'#5a4a44'});v.position.set(40,0,-180);g.add(v);g.userData.vol=v}
 if(o.stars)g.add(stars(300,380));return null};
ENV.lab=(g,L,o)=>{const fl=box(60,0.4,60,'#4a4036',{out:0,cast:false});fl.position.y=-0.2;g.add(fl);const wall=box(60,22,0.5,'#2a3248',{out:0,cast:false});wall.position.set(0,11,-14);g.add(wall);for(const s of[-1,1]){const w=box(0.5,22,60,'#262d42',{out:0,cast:false});w.position.set(s*26,11,0);g.add(w)}
 for(let k=0;k<3;k++){const wn=box(5,7,0.3,'#0b1226',{out:0.02,cast:false});wn.position.set(-14+k*14,12,-13.6);g.add(wn);const fr=box(5.4,7.4,0.2,'#6b5a42',{out:0.02,cast:false});fr.position.set(-14+k*14,12,-13.75);g.add(fr)}
 const bench=box(14,1.4,3.5,'#6b4a2e');bench.position.set(-7,0.7,-10);g.add(bench);const b2=box(10,1.4,3,'#6b4a2e');b2.position.set(12,0.7,-9);g.add(b2);
 for(let k=0;k<9;k++){const bt=M(new THREE.CylinderGeometry(0.3,0.35,1.2+rnd(k)*0.6,8),['#5ad07a','#d05a5a','#5a8ad0','#d0c05a'][k%4],{out:0.05});bt.position.set(-12+k*1.3,2.1,-10);g.add(bt)}
 if(o.shelf!==false){const sh=box(10,0.3,1.4,'#4a3020');sh.position.set(-18,8,-13);g.add(sh);for(let k=0;k<5;k++){const bk=box(0.5,1.4,0.9,['#a33','#3a7','#37a','#aa3','#a3a'][k]);bk.position.set(-21+k*0.9,8.9,-13);g.add(bk)}}
 return null};
ENV.space=(g,L,o)=>{g.add(stars(900,420));if(o.earth!==false){const e=P.earth({r:o.er||26});e.position.set(o.ep?o.ep[0]:-50,o.ep?o.ep[1]:30,-140);g.add(e);g.userData.up=e.userData.upd}
 if(o.moon!==false){const m=terrain(500,70,(x,z)=>{const r=Math.hypot(x,z);return (Math.sin(x*0.08)*0.8+Math.cos(z*0.07)*0.8)*smoothstep(8,40,r)},'#9a9aa2');g.add(m);for(let k=0;k<16;k++){const c=new THREE.Mesh(new THREE.CircleGeometry(2+rnd(k)*5,18),new THREE.MeshBasicMaterial({color:'#7a7a84'}));c.rotation.x=-Math.PI/2;c.position.set((rnd(k)-.5)*100,0.05,-10-rnd(k*3)*70);g.add(c)}for(let k=0;k<8;k++){const r=P.rock({s:0.5+rnd(k)*1.5,seed:k,col:'#8a8a92'});r.position.set((rnd(k*5)-.5)*60,0,-8-rnd(k*7)*40);g.add(r)}}
 return (lt,t)=>{if(g.userData.up)g.userData.up(lt,t)}};
ENV.jungle=(g,L,o)=>{const gr=terrain(500,60,(x,z)=>Math.sin(x*0.08)*1.2+Math.cos(z*0.09)*1.1,'#4f9a42');g.add(gr);for(let k=0;k<40;k++){const a=rnd(k)*6.28,r=14+rnd(k*3)*70;const t=P.palm({s:1.3+rnd(k)*1.2,lean:(rnd(k*5)-.5)*0.5,seed:k});t.position.set(Math.cos(a)*r,0,Math.sin(a)*r-20);g.add(t)}
 for(let k=0;k<50;k++){const f=M(new THREE.ConeGeometry(0.9,3.2,5),'#3f8a35',{out:0.04});f.scale.set(1,1,0.25);f.position.set((rnd(k*5)-.5)*80,1.2,(rnd(k*9)-.5)*60-10);f.rotation.set(0.3,rnd(k)*6,0.4);g.add(f)}
 if(o.volcano!==false){const v=P.volcano({erupt:o.erupt,s:2,col:'#4a3f3a'});v.position.set(-70,0,-210);g.add(v)}const ms=mist('#e8f4e0',10,2,0.12);ms.forEach(m=>g.add(m));
 return (lt,t)=>{ms.forEach(m=>m.position.set(((m.userData.i*13+t*1.2)%110)-55,m.userData.y,-20-m.userData.i*5))}};
ENV.island=(g,L,o)=>{const w=ENV.ocean(g,L,{amp:0.35,clouds:true,moon:o.moon,stars:o.stars,sun:o.sun});const isl=terrain(160,70,(x,z)=>{const r=Math.hypot(x*0.8,z);return Math.max(-3,6-r*0.11-Math.sin(x*0.2)*0.6)*1.0+ (r<22?0.0:0)},null,(y)=>y<0.4?'#e6d49a':y<2.4?'#7fb25a':'#5a9a46');isl.position.y=0.0;g.add(isl);
 for(let k=0;k<(o.palms??12);k++){const a=rnd(k)*6.28,r=12+rnd(k*3)*30;const p=P.palm({s:1+rnd(k)*0.6,lean:(rnd(k*5)-.5)*0.5,seed:k});p.position.set(Math.cos(a)*r,0.2,Math.sin(a)*r*0.9-10);g.add(p)}
 for(let k=0;k<8;k++){const r=P.rock({s:1+rnd(k)*1.5,seed:k});r.position.set((rnd(k*5)-.5)*70,0,-rnd(k*7)*40+5);g.add(r)}return w};
ENV.loch=(g,L,o)=>{const w=ENV.ocean(g,L,{amp:0.12,water:'#2f5a4f',clouds:false});for(let k=0;k<12;k++){const a=-0.9+k*0.34*0.8;const hgt=40+rnd(k)*40;const m=M(new THREE.ConeGeometry(30+rnd(k*3)*20,hgt,7),['#4a5a4a','#56684f','#3f5043'][k%3],{out:0.01});m.position.set(-180+k*34,hgt/2-2,-170-rnd(k*5)*60);g.add(m);const sn=M(new THREE.ConeGeometry(11,hgt*0.28,7),'#f2f6f8',{out:0});sn.position.set(m.position.x,hgt*0.88,m.position.z);g.add(sn)}
 for(let k=0;k<26;k++){const t=pine();const a=rnd(k)*6.28;t.position.set((k%2?-1:1)*(40+rnd(k)*40),0,-rnd(k*3)*140-20);t.scale.setScalar(2+rnd(k*5)*1.6);g.add(t)}const sh=terrain(500,2,()=>-0.5,'#3a4a34');sh.position.y=-0.5;g.add(sh);
 const ms=mist('#e0ece6',14,2,0.2);ms.forEach(m=>g.add(m));return (lt,t)=>{w(lt,t);ms.forEach(m=>m.position.set(((m.userData.i*11+t*1.5)%140)-70,m.userData.y,-10-m.userData.i*6))}};
ENV.field=(g,L,o)=>{const gr=terrain(600,70,(x,z)=>{const r=Math.hypot(x,z);return (Math.sin(x*0.05)*2+Math.cos(z*0.06)*2)*smoothstep(10,50,r)},'#6aaa4a');g.add(gr);for(let k=0;k<30;k++){const t=tree();t.position.set((rnd(k)-.5)*220,0,-20-rnd(k*3)*140);t.scale.setScalar(1.4+rnd(k*5));g.add(t)}clouds(g,8,40,400);return null};
ENV.sky=(g,L,o)=>{const arr=clouds(g,12,o.y??-10,320,o.cc||'#d9e3ef',-80);const arr2=[];if(o.sun!==false)sunDisc(g,40,60,-300,16,'#fff2b0');return (lt,t)=>{arr.concat(arr2).forEach((c,k)=>{c.position.x+=0})}};
ENV.room=(g,L,o)=>{const fl=box(60,0.4,60,o.floor||'#7b6a58',{out:0,cast:false});fl.position.y=-0.2;g.add(fl);const wall=box(60,20,0.5,o.wall||'#d7d1c0',{out:0,cast:false});wall.position.set(0,10,-12);g.add(wall);for(const s of[-1,1]){const w=box(0.5,20,60,o.wall||'#d7d1c0',{out:0,cast:false});w.position.set(s*22,10,0);g.add(w)}return null};
