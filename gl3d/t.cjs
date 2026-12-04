const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const srv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'Content-Type':f.endsWith('.js')||f.endsWith('.mjs')?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});r.end(d)})}).listen(8124);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const pg=await b.newPage({viewport:{width:720,height:1280}});pg.on('console',m=>console.log('console',m.text()));pg.on('pageerror',e=>console.log('err',e.message));
await pg.goto('http://localhost:8124/test.html');await pg.waitForFunction('window.ready===true',null,{timeout:60000});
const t0=Date.now();for(let i=0;i<6;i++){await pg.evaluate(`renderFrame(${i*0.1})`);const png=await pg.locator('#c').screenshot({type:'jpeg',quality:92});if(i==3)fs.writeFileSync('t.jpg',png)}
console.log('s/frame',(Date.now()-t0)/6000);await b.close();srv.close()})();
