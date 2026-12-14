const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('console',m=>console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8765/escena.html');await p.waitForFunction('window.ready');
for(const t of [0,3]){const s=Date.now();await p.evaluate(t=>render(t),t);await p.screenshot({path:`f${t}.jpg`,quality:85,type:'jpeg'});console.log('t',t,Date.now()-s,'ms')}
await b.close()})();
