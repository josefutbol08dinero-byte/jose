const {chromium}=require('playwright');
const fs=require('fs');
const durs=[6.8,8.4,5.84,8.4,17.52].map(d=>Math.ceil(d*1000)+300);
(async()=>{
  const browser=await chromium.launch({args:['--no-sandbox','--autoplay-policy=no-user-gesture-required']});
  const ctx=await browser.newContext({viewport:{width:540,height:960},recordVideo:{dir:'/home/user/jose/gardner-3d/raw',size:{width:540,height:960}}});
  const p=await ctx.newPage();
  const created=Date.now();
  await p.goto('file:///home/user/jose/gardner-3d/index.html');
  await p.waitForTimeout(800);
  const t0=Date.now()-created;
  await p.evaluate(()=>{document.getElementById('start').style.display='none';});
  const starts=[];let acc=0;
  for(let n=0;n<5;n++){
    starts.push(acc);
    await p.evaluate(n=>{document.querySelectorAll('.scene').forEach((s,k)=>{s.classList.toggle('on',k===n);if(k===n){s.style.display='none';void s.offsetWidth;s.style.display=''}})},n);
    await p.waitForTimeout(durs[n]);acc+=durs[n];
  }
  await ctx.close();await browser.close();
  fs.writeFileSync('/home/user/jose/gardner-3d/raw/meta.json',JSON.stringify({t0,starts}));
  console.log('ok',t0,starts);
})();
