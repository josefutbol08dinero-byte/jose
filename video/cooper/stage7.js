// ===== 7: el salto — rampa trasera y caída en la tormenta =====
{const g=stage(7);g.add(stars(100,300));
 const A=new THREE.Group();g.add(A);
 const fl=box(7,0.3,40,'#6f6354',{out:0,cast:false});fl.position.set(0,-0.15,-12);A.add(fl);
 for(const sx of[-1,1]){const w=box(0.3,6.4,40,'#dcd7ca',{out:0,cast:false});w.position.set(sx*3.5,3,-12);A.add(w);for(let k=0;k<6;k++){const win=box(0.2,1.2,0.9,'#2a3a55',{out:0.03,cast:false});win.position.set(sx*3.3,3.6,-4-k*3.5);A.add(win)}}
 const ce=box(7.4,0.3,40,'#ece8dc',{out:0,cast:false});ce.position.set(0,6.3,-12);A.add(ce);
 const ramp=box(5,0.2,8,'#8a8f99',{out:0.03});ramp.position.set(0,-0.5,-26);ramp.rotation.x=0.45;A.add(ramp);
 const skyBox=box(30,24,0.2,'#0a1226',{out:0,cast:false});skyBox.position.set(0,6,-34);A.add(skyBox);
 const bolt=new THREE.Mesh(new THREE.PlaneGeometry(5,20),new THREE.MeshBasicMaterial({color:'#e8f0ff',transparent:true,opacity:0}));bolt.position.set(-3,8,-33.5);A.add(bolt);
 const warn=new THREE.PointLight('#ff3b3b',0,40);warn.position.set(0,5.5,-8);A.add(warn);
 const cj=cooper();A.add(cj.g);const pk2=box(0.9,1.1,0.5,'#e67e22',{out:0.05});pk2.position.set(0,1.9,-0.5);cj.root.add(pk2);
 const papers=[];for(let k=0;k<16;k++){const p=new THREE.Mesh(new THREE.PlaneGeometry(0.5,0.65),new THREE.MeshBasicMaterial({color:'#fffbe8',side:THREE.DoubleSide}));A.add(p);papers.push(p)}
 const B=new THREE.Group();g.add(B);const pl=plane();pl.position.set(0,60,0);B.add(pl);
 const fall=cooper();B.add(fall.g);const pk=box(0.9,1.1,0.5,'#e67e22',{out:0.05});pk.position.set(0,1.9,-0.5);fall.root.add(pk);
 const forest=new THREE.Group();for(let k=0;k<220;k++){const t=pine();t.position.set((rnd(k)-.5)*220,0,(rnd(k*3)-.5)*220-20);t.scale.setScalar(1+rnd(k*7)*0.9);forest.add(t)}B.add(forest);B.add(ground('#16301f',500,40));
 const rain=new THREE.InstancedMesh(new THREE.BoxGeometry(0.06,1.8,0.06),new THREE.MeshBasicMaterial({color:'#cfe3f5',transparent:true,opacity:0.65}),1200);g.add(rain);const o=new THREE.Object3D();
 st[7]={g,u(lt){const flash=(Math.sin(lt*17)>0.96||Math.sin(lt*7+2)>0.985)?1:0;dark(flash?'#8ea6d6':'#0a1020');scene.fog.near=20;scene.fog.far=130;sun.intensity=flash?3.2:0.8;hemi.intensity=flash?3:0.9;sun.color.set('#9fb5ff');
  const inA=lt<1.9;A.visible=inA;B.visible=!inA;
  for(let i=0;i<1200;i++){const yy=((60-(lt*55+rnd(i)*120)%60)+60)%60;if(inA)o.position.set(-6+rnd(i*3)*12,yy*0.25+0.5,-40+rnd(i*5)*30);else o.position.set(-25+rnd(i*3)*50,yy,-20+rnd(i*5)*40);o.rotation.z=0.2;o.updateMatrix();rain.setMatrixAt(i,o.matrix)}rain.instanceMatrix.needsUpdate=true;
  if(inA){bolt.material.opacity=flash?0.9:0;warn.intensity=(Math.floor(lt*3)%2?60:0);
   const run=sm((lt-1.55)/0.35);cj.g.position.set(0,0,lerp(2,-20,run*run));cj.g.rotation.set(0,Math.PI,0);
   cj.pose({walk:lt>1.55?1:0,phase:lt*14,armRx:lt>1.0?-0.6:0,armLx:lt>1.0?-0.6:0,brow:0.25,mouth:0,tilt:Math.sin(lt*21)*0.03});
   cj.g.position.y=lt>1.75?Math.max(0,Math.sin((lt-1.75)*9)*1.4):0;
   papers.forEach((p,k)=>{const u=((lt*0.7+rnd(k))%1);p.position.set((rnd(k*3)-.5)*5,1.5+rnd(k*5)*3.5,lerp(4,-30,u));p.rotation.set(lt*6+k,lt*4,k)});
   return keyCam(lt,[[0,[0.4,3.3,9],[0,2.6,-20],54],[1.4,[0.2,3.1,7],[0,2.6,-20],50],[1.9,[0,2.8,3],[0,2.2,-20],44]])}
  const tb=lt-1.9;const t=clamp(tb/3.1,0,1);const y=lerp(48,2.6,t*t*0.9+t*0.1),z=lerp(-6,0,t);fall.g.position.set(lerp(0,-3,t),y,z);fall.g.rotation.set(0.25+t*2.4,lt*1.3,Math.sin(lt*3)*0.5);
  fall.pose({walk:0,armRx:-2.4+Math.sin(lt*9)*0.5,armLx:-2.4+Math.cos(lt*9)*0.5,mouth:1,brow:-0.3,look:0});
  pl.position.set(10+tb*14,52,-8);pl.rotation.y=Math.PI/2;pl.rotation.z=0.1;
  const camY=lerp(46,4,Math.min(1,t*1.1));return keyCam(tb,[[0,[-14,50,16],[0,47,-6],54],[0.3,[-14,46,16],[0,46,-4],48],[3.2,[-14,camY+2,14],[-3,camY-1,0],44]])},light:[20,60,20]}}
