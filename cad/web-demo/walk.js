// SPDX-License-Identifier: GPL-3.0-or-later
const {chromium}=require('playwright');
(async()=>{const [,,W=1000,Hh=700,tag='w']=process.argv;const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const mob=+W<600;
const p=await b.newPage({viewport:{width:+W,height:+Hh},hasTouch:mob,isMobile:mob});p.on('console',m=>/Driver|fonts|ERR_FAILED/.test(m.text())||console.log('con',m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/fonts.*',r=>r.abort());await p.goto('http://localhost:8123/th01-demo/');await p.waitForFunction(()=>window.TH,null,{timeout:60000});await p.waitForTimeout(900);
const shot=async n=>{await p.screenshot({path:tag+'_'+n+'.jpg',type:'jpeg',quality:85});};await shot('0orbit');await p.click('#vWalk');await p.waitForTimeout(300);await shot('1start');
// steer by yaw and held key, in simulated time
const go=(tx,ty,max=9)=>p.evaluate(([tx,ty,max])=>{const T=TH,c=T.cam;let t=0;const key=(k,c)=>dispatchEvent(new KeyboardEvent(k,{code:c}));const rr=T.gl.render;T.gl.render=()=>{};key('keydown','KeyW');let d;while(t<max){const x=c.position.x,y=-c.position.z;d=Math.hypot(tx-x,ty-y);if(d<.08)break;T.look(tx,ty);T.frame(1/60);t+=1/60}key('keyup','KeyW');for(let i=0;i<60;i++)T.frame(1/60);T.gl.render=rr;return [+(c.position.x).toFixed(2),+(-c.position.z).toFixed(2),+c.position.y.toFixed(2),'left',+d.toFixed(2),'s',+t.toFixed(1)]},[tx,ty,max]);
const look=(x,y,z)=>p.evaluate(([x,y,z])=>{TH.look(x,y,z);TH.frame(1/60,true)},[x,y,z]);
for(const [n,x,y,l] of [['2foot',8.9,0,[7.2,0,1.8]],['3steps',7.9,0,[5,0,1.9]],['4kitchen',6.6,.0,[5,.1,2]],['5garden',5.1,.12,[4.8,-1,2]],['6table',3.9,.1,[2.7,-.3,1.8]],['7stairfoot',3.9,.75,[2.4,.8,2.4]],['8up',2.4,.8,[0,0,2.6]],['9bed',1.2,.0,[-.2,0,2.6]],['aback',2.4,.8,[4,.8,1.6]],['bdown',3.9,.8,[3.9,1.3,1.8]],['cout',3.95,2.9,[3.9,1,1.9]],['dground',3.95,4.5,[3.9,1,1.9]]]){console.log(n,JSON.stringify(await go(x,y)));await look(...l);await p.waitForTimeout(60);await shot(n)}
await b.close()})()
