#!/bin/bash
# uso: check.sh <carpeta> -> prueba todos los fotogramas sin navegador y muestra errores
S=/tmp/claude-0/-home-user-jose/3c5850af-2706-57d9-9cd9-cefa81a20b64/scratchpad; D=$(realpath $1)
cd $D && cat words.js ../motor2d/common.js ../motor2d/cine.js timeline.js > bundle.js && cd $S/engine && node -e "
global.window={};global.document={createElement:()=>({getContext:()=>({measureText:s=>({width:s.length*10}),set font(v){}})})};const fs=require('fs');try{eval(fs.readFileSync('lib.js','utf8')+fs.readFileSync('$D/bundle.js','utf8'))}catch(e){console.log('LOAD',e.message);process.exit()}
const tl=window.TIMELINE;let bad=0;for(let t=0;t<tl.end;t+=0.2){const sc=tl.scenes.find(s=>t>=s.t0&&t<s.t1);try{const c=sc.cam(t-sc.t0,t);const o=sc.draw(t-sc.t0,t,c);if(/NaN|undefined/.test(o)&&bad++<6)console.log('bad',t.toFixed(1),o.match(/.{50}(NaN|undefined).{10}/)?.[0])}catch(e){if(bad++<6)console.log('ERR',t.toFixed(1),e.message)}}console.log('errores',bad)" 2>&1 | head -8
