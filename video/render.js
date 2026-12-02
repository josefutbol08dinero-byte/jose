const {chromium}=require('playwright-core');const http=require('http');const fs=require('fs');const path=require('path');
const [,, a0, a1, outDir, step] = process.argv; // frame range
const FPS=+(process.env.FPS||24);
const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}
 r.writeHead(200,{'Content-Type':f.endsWith('.html')?'text/html':f.endsWith('.json')?'application/json':'text/javascript'});r.end(d)})}).listen(0);
(async()=>{const port=srv.address().port;
 const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 p.on('console',m=>console.log('console:',m.text()));p.on('pageerror',e=>console.log('pageerror:',e.message));
 await p.goto(`http://localhost:${port}/${process.env.PAGE||"scene.html"}?proj=${process.env.PROJ||""}&rs=${process.env.RS||1}`);await p.waitForFunction('window.ready===true',null,{timeout:60000});
 fs.mkdirSync(outDir,{recursive:true});
 const list=process.env.FRAMES?process.env.FRAMES.split(',').map(Number):null;
 for(let f=list?0:+a0;list?f<list.length:f<+a1;f+=list?1:+(step||1)){const fr=list?list[f]:f;await p.evaluate(t=>window.renderAt(t),fr/FPS);
  await p.screenshot({path:`${outDir}/f${String(fr).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});
  if(fr%24==0)console.log('frame',fr)}
 await b.close();srv.close();})();
