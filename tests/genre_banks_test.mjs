import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';
import {factoryNames} from '../web/factory-names.js';
const wasm=fs.readFileSync(new URL('../web/animate.wasm',import.meta.url));
const hash=b=>createHash('sha256').update(b).digest('hex');
async function fresh(){const {instance:{exports:e}}=await WebAssembly.instantiate(wasm);e.af_init();return e;}
function save(e){const n=e.af_project_size(),b=new Uint8Array(n);for(let at=0;at<n;at+=1024){const count=Math.min(1024,n-at);assert.equal(e.af_project_read(at,count),count);b.set(new Uint8Array(e.memory.buffer,e.af_project_buffer(),count),at);}return b;}
function load(e,b){assert.equal(e.af_project_begin(b.length),1);for(let at=0;at<b.length;at+=1024){const count=Math.min(1024,b.length-at);new Uint8Array(e.memory.buffer,e.af_project_buffer(),count).set(b.subarray(at,at+count));assert.equal(e.af_project_write(at,count),1);}assert.equal(e.af_project_commit(),1);}
const originals=JSON.parse(fs.readFileSync(new URL('./fixtures/bank1-project-sha256.json',import.meta.url)));
// Compare the original v5 bytes, excluding only the new device extension.
function legacyHash(e){
 const project=save(e),v5=new Uint8Array(project.length-84);
 assert.equal(new DataView(project.buffer).getUint32(4,true),6);
 assert.equal(project[464],0);assert.equal(project[532],0);
 v5.set(project.subarray(0,464));v5.set(project.subarray(548),464);
 const words=new DataView(v5.buffer);
 words.setUint32(4,5,true);words.setUint32(8,v5.length,true);words.setUint32(12,0,true);
 let crc=2166136261;for(const b of v5)crc=Math.imul(crc^b,16777619);
 words.setUint32(12,crc,true);return hash(v5);
}
for(let i=0;i<16;i++){const e=await fresh();assert.equal(e.af_patch_load(i),1);assert.equal(e.af_patch_confirm(),1);assert.equal(legacyHash(e),originals[i],`Bank 1 patch ${i+1} preserved exactly`);}
const tempos=[[128,132,126,136,130,124,134,128,138,132,126,140,130,136,124,134],[64,68,72,60,76,66,70,62,80,74,68,72,64,78,66,70],[132,136,138,128,140,134,142,130,136,138,132,144,128,140,134,138]];
const sounds=new Set(),phrases=new Set();
for(let i=16;i<64;i++){
 const e=await fresh();assert.equal(e.af_patch_load(i),1);assert.equal(e.af_patch_confirm(),1);
 assert.equal(e.af_get(0,0,6,0),0,'Loading never starts playback');
 assert.equal(e.af_get(0,0,12,8),tempos[Math.floor(i/16)-1][i%16]);
 const params=[];for(let slot=0;slot<4;slot++)for(let p=0;p<20;p++)params.push(e.af_get(0,slot,0,p));sounds.add(JSON.stringify(params));
 const steps=[];let lastPage=0;for(let lane=0;lane<10;lane++)for(let step=0;step<128;step++){const on=e.af_get(lane,0,4,step);if(on){steps.push([lane,step,...[0,1,2,3].map(k=>e.af_get(lane,0,5,step*4+k))]);if(step>=112)lastPage++;}}
 assert.ok(lastPage,`${factoryNames[i]} reaches page 8`);phrases.add(JSON.stringify(steps));
 const exported=save(e),roundtrip=await fresh();load(roundtrip,exported);
 assert.deepEqual(save(roundtrip),exported,`${factoryNames[i]} preserves the complete project`);
 assert.equal(e.af_set(0,0,6,0,1),1);e.af_patch_load(i);e.af_patch_confirm();assert.equal(e.af_get(0,0,6,0),1,'Loading preserves live playback');
}
assert.equal(sounds.size,48);assert.equal(phrases.size,48);
const archive=JSON.parse(fs.readFileSync(new URL('../web/legacy-factory.json',import.meta.url)));
assert.equal(archive.patches.length,6);
for(const p of archive.patches){const b=gunzipSync(Buffer.from(p.gzip,'base64'));assert.equal(b.length,p.bytes);assert.equal(hash(b),p.sha256);load(await fresh(),b);}
console.log('PASS: Bank 1 exact project bytes; 48 unique sounds/128-step phrases, aligned tempo, project roundtrips, transport preservation; six archived original imports.');
