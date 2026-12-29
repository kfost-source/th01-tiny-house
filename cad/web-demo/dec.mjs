// SPDX-License-Identifier: GPL-3.0-or-later
import fs from 'fs';import zlib from 'zlib';import {MeshoptDecoder as D} from './nm/node_modules/meshoptimizer/index.js';await D.ready;
const b=zlib.gunzipSync(fs.readFileSync(process.argv[2]||'site/th01-demo/data/model.bin.gz')),n=b.readUInt32LE(0),H=JSON.parse(b.subarray(4,4+n));const at=([o,l])=>new Uint8Array(b.subarray(4+n+o,4+n+o+l));
fs.mkdirSync('raw',{recursive:true});fs.writeFileSync('raw/H.json',JSON.stringify(H));
for(const [k,p] of Object.entries(H.parts)){const v=new Uint8Array(p.nv*p.stride),i=new Uint8Array(p.ni*4);D.decodeVertexBuffer(v,p.nv,p.stride,at(p.v));D.decodeIndexBuffer(i,p.ni,4,at(p.i));fs.writeFileSync(`raw/${k}.v`,v);fs.writeFileSync(`raw/${k}.i`,i)}
fs.writeFileSync('raw/groundh',at(H.ground.h));fs.writeFileSync('raw/treesd',at(H.trees.d));
