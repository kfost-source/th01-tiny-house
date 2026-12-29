// SPDX-License-Identifier: GPL-3.0-or-later
import fs from 'fs';import zlib from 'zlib';import {MeshoptEncoder as M} from './nm/node_modules/meshoptimizer/index.js';
import {MeshoptDecoder as D} from './site_dec.mjs';
await M.ready;await D.ready;
const H=JSON.parse(fs.readFileSync('new/H.json')),out=[];let o=0;const add=b=>{const r=[o,b.length];out.push(Buffer.from(b));const pad=(4-b.length%4)%4;out.push(Buffer.alloc(pad));o+=b.length+pad;return r};
for(const [k,p] of Object.entries(H.parts)){const v=new Uint8Array(fs.readFileSync(`new/${k}.v`)),ib=fs.readFileSync(`new/${k}.i`),I=new Uint32Array(ib.buffer.slice(ib.byteOffset,ib.byteOffset+ib.length));
 const [remap,n]=M.reorderMesh(I,true,true);const w=new Uint8Array(n*p.stride);for(let i=0;i<remap.length;i++)if(remap[i]!==0xffffffff)w.set(v.subarray(i*p.stride,(i+1)*p.stride),remap[i]*p.stride);
 p.nv=n;p.v=add(M.encodeVertexBufferLevel(w,n,p.stride,3,0));p.i=add(M.encodeIndexBuffer(new Uint8Array(I.buffer),I.length,4));
 const c=new Uint8Array(n*p.stride);D.decodeVertexBuffer(c,n,p.stride,new Uint8Array(out[out.length-4]));if(Buffer.compare(Buffer.from(c),Buffer.from(w)))throw k}
H.ground.h=add(fs.readFileSync('raw/groundh'));H.trees.d=add(fs.readFileSync('raw/treesd'));
H.walk={c:.05,x:-5,y:-3.2,nx:300,ny:128,d:add(fs.readFileSync('new/walk.bin'))};
let j=Buffer.from(JSON.stringify(H));j=Buffer.concat([j,Buffer.alloc((4-j.length%4)%4,32)]);const n=Buffer.alloc(4);n.writeUInt32LE(j.length);const z=zlib.gzipSync(Buffer.concat([n,j,...out]),{level:9});fs.writeFileSync(process.argv[2],z);console.log(z.length)
