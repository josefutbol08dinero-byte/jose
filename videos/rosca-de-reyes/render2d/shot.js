const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const root=__dirname,types={'.js':'text/javascript','.html':'text/html','.json':'application/json','.woff2':'font/woff2','.wav':'audio/wav'};
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'Content-Type':types[path.extname(f)]||'application/octet-stream'});r.end(d);});}).listen(0);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:+process.argv[3]||2000,height:+process.argv[4]||1100}});
p.on('pageerror',e=>console.error('ERR',e.message));await p.goto(`http://localhost:${srv.address().port}/${process.argv[2]}`);await p.waitForFunction('window.ok',null,{timeout:20000});
await p.screenshot({path:process.argv[5]||'/tmp/claude-0/s/203130014557/scratchpad/test.png'});await b.close();srv.close();})();
