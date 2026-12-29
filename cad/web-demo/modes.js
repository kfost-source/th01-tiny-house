// SPDX-License-Identifier: GPL-3.0-or-later
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const mob=process.argv[2]=='m';
const p=await b.newPage({viewport:mob?{width:390,height:760}:{width:1200,height:760},hasTouch:mob,isMobile:mob});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&!/ERR_FAILED/.test(m.text())&&console.log('con',m.text()));
await p.route('**/fonts.*',r=>r.abort());await p.goto('http://localhost:8123/th01-demo/');await p.waitForFunction(()=>window.TH,null,{timeout:60000});await p.waitForTimeout(800);
const T=process.argv[2]+'o_',s=n=>p.screenshot({path:T+n+'.jpg',type:'jpeg',quality:85}),pos=()=>p.evaluate(()=>TH.cam.position.toArray().map(v=>+v.toFixed(2)).join(' '));
await p.click('#vWalk');const a=await pos();const f=p.locator('#fly button[data-f=in]');await f.dispatchEvent('pointerdown',{pointerId:1}).catch(()=>{});const bb=await f.boundingBox();await p.mouse.move(bb.x+9,bb.y+9);await p.mouse.down();await p.waitForTimeout(2500);await p.mouse.up();console.log('hold forward',a,'->',await pos());await p.waitForTimeout(2500);const c=await pos();await p.waitForTimeout(600);console.log('stops after release',c===await pos());
await p.click('#vRoam');await p.waitForTimeout(300);console.log('explore',await pos(),await p.locator('#fly').innerText());await s('explore');
await p.click('#vIn');for(const r of ['Kitchen','Garden','Table','Bath','Bed']){await p.click(`#rooms button:text("${r}")`);await p.waitForTimeout(500);await s('in'+r)}
await p.click('#vWalk');await p.waitForTimeout(300);console.log('walk again',await pos());await p.click('#vOrbit');await p.waitForTimeout(500);console.log('orbit',await pos());await s('orbit');
await p.click('#vRoam');await p.waitForTimeout(200);console.log('explore labels',await p.locator('#fly').innerText());await b.close()})()
