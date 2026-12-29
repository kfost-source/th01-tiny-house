// SPDX-License-Identifier: GPL-3.0-or-later
// node shot.js outprefix views.json [w h mobile]
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [,,out,vf,w=1280,h=800]=process.argv;const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:+w,height:+h}});p.on('console',m=>console.log('con',m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/fonts.*',r=>r.abort());await p.goto('http://localhost:8123/th01-demo/');await p.waitForFunction(()=>window.TH,null,{timeout:90000});
for(const [n,pos,tg,fov] of JSON.parse(fs.readFileSync(vf))){await p.evaluate(([pos,tg,fov])=>{const T=TH,c=T.cam;T.orbit.enabled=false;T.orbit.minDistance=0;T.orbit.maxDistance=99;T.orbit.maxPolarAngle=3.14;T.orbit.enableDamping=false;c.near=.02;c.fov=fov||50;c.updateProjectionMatrix();c.position.set(pos[0],pos[2],-pos[1]);T.orbit.target.set(tg[0],tg[2],-tg[1]);T.frame(9,true);T.frame(9,true)},[pos,tg,fov]);
await p.waitForTimeout(150);await p.screenshot({path:out+n+'.jpg',type:'jpeg',quality:85,timeout:120000});console.log(n)}
await b.close()})()
