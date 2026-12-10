// Uso: node render.js [inicio] [fin] [fps] [salida|--stills t1,t2,...]
const http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const {chromium}=require('playwright');
const root=__dirname, types={'.js':'text/javascript','.html':'text/html','.json':'application/json','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});r.end(d);});}).listen(0);
(async()=>{
  const port=srv.address().port;
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
  const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  p.on('console',m=>{if(m.type()==='error')console.error('PAGE',m.text())}); p.on('pageerror',e=>console.error('PAGEERR',e.message));
  await p.goto(`http://localhost:${port}/index.html`);
  await p.waitForFunction('window.ready||window.err',null,{timeout:60000});
  const err=await p.evaluate('window.err'); if(err){console.error(err);process.exit(1);}
  const args=process.argv.slice(2);
  fs.writeFileSync(path.join(root,'sfx.json'),JSON.stringify(await p.evaluate('window.SFX')));
  if(args[0]==='--stills'){
    for(const t of args[1].split(',').map(Number)){await p.evaluate(t=>window.renderFrame(t),t);await p.screenshot({path:path.join(args[2]||'.',`still_${t.toFixed(2)}.jpg`),type:'jpeg',quality:88});}
    await b.close();srv.close();return;
  }
  const total=await p.evaluate('window.TOTAL'); const t0=+(args[0]||0), t1=+(args[1]||total), fps=+(args[2]||30), out=args[3]||'video.mp4';
  const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
  const n=Math.round((t1-t0)*fps); const st=Date.now();
  for(let i=0;i<n;i++){
    const t=t0+i/fps; await p.evaluate(t=>window.renderFrame(t),t);
    const buf=await p.screenshot({type:'jpeg',quality:93});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    if(i%150===0) console.log(`frame ${i}/${n} t=${t.toFixed(2)} ${((Date.now()-st)/1000).toFixed(0)}s`);
  }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); srv.close(); console.log('listo',out);
})();
