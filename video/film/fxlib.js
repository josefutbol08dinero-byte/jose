const glowTex=tex((c,w,h)=>{const g=c.createRadialGradient(w/2,h/2,0,w/2,h/2,w/2);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(0.25,'rgba(255,255,255,0.55)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,w,h)},128,128);
const glow=(col,size,op=1)=>{const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex,color:col,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,opacity:op,fog:false}));sp.scale.set(size,size,1);return sp};
const fogTex=tex((c,w,h)=>{const g=c.createRadialGradient(w/2,h/2,0,w/2,h/2,w/2);g.addColorStop(0,'rgba(255,255,255,0.5)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,w,h)},128,128);
const mist=(col,n,y,op)=>{const arr=[];for(let i=0;i<n;i++){const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:fogTex,color:col,transparent:true,depthWrite:false,opacity:op}));sp.scale.set(16+rnd(i)*12,5+rnd(i*3)*3,1);sp.userData={i,y:y+rnd(i*5)*2};arr.push(sp)}return arr};
function terrain(size,seg,fn,color,vcol){const geo=new THREE.PlaneGeometry(size,size,seg,seg);geo.rotateX(-Math.PI/2);const p=geo.attributes.position;const cols=vcol?new Float32Array(p.count*3):null;const c=new THREE.Color();
 for(let i=0;i<p.count;i++){const y=fn(p.getX(i),p.getZ(i));p.setY(i,y);if(vcol){c.set(vcol(y,p.getX(i),p.getZ(i)));cols[i*3]=c.r;cols[i*3+1]=c.g;cols[i*3+2]=c.b}}
 if(vcol)geo.setAttribute('color',new THREE.BufferAttribute(cols,3));geo.computeVertexNormals();
 const m=new THREE.Mesh(geo,new THREE.MeshToonMaterial({color:vcol?'#ffffff':color,vertexColors:!!vcol,gradientMap:grad}));m.receiveShadow=true;m.castShadow=false;return m}
const smoothstep=(a,b,x)=>{const t=clamp((x-a)/(b-a),0,1);return t*t*(3-2*t)};
