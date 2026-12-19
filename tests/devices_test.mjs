import fs from 'node:fs';import assert from 'node:assert/strict';
const bytes=fs.readFileSync(new URL('../web/animate.wasm',import.meta.url));
async function fresh(){const{instance:{exports:e}}=await WebAssembly.instantiate(bytes);e.af_init();return e;}
function save(e){const n=e.af_project_size();assert.ok(n);const bytes=new Uint8Array(n);for(let at=0;at<n;at+=1024){const count=Math.min(1024,n-at);assert.equal(e.af_project_read(at,count),count);bytes.set(new Uint8Array(e.memory.buffer,e.af_project_buffer(),count),at);}return bytes;}
function load(e,bytes){assert.equal(e.af_project_begin(bytes.length),1);for(let at=0;at<bytes.length;at+=1024){const count=Math.min(1024,bytes.length-at);new Uint8Array(e.memory.buffer,e.af_project_buffer(),count).set(bytes.subarray(at,at+count));assert.equal(e.af_project_write(at,count),1);}return e.af_project_commit();}
const e=await fresh(),press=b=>{e.af_button(b,1,0);e.af_button(b,0,0);};
const dry=await fresh(),zero=await fresh();
for(const a of [dry,zero]){
 assert(a.af_control_set(0,2));a.af_encoder(1,-32);a.af_key(60,110);
}
assert(zero.af_control_set(0,15));zero.af_encoder(0,1);zero.af_encoder(1,-50);
for(let i=0;i<700;i++){
 dry.af_render(32);zero.af_render(32);
 const audio=a=>new Float32Array(a.memory.buffer,a.af_output(),64);
 assert.deepEqual(audio(dry),audio(zero));
}
const knob=(k,d)=>e.af_encoder(k-1,d),get=i=>e.af_get(0,0,16,i);
function render(){
 let peak=0;
 for(let i=0;i<800;i++){
  e.af_render(32);
  for(const v of new Float32Array(e.memory.buffer,e.af_output(),64)){
   assert(Number.isFinite(v)&&Math.abs(v)<=1);peak=Math.max(peak,Math.abs(v));
  }
 }
 return peak;
}
assert.equal(e.af_get(0,0,12,7),12);
e.af_button(0,1,0);press(10);e.af_button(0,0,0);assert.equal(e.af_control_get(0),14);
knob(6,1);e.af_pad(2,1);e.af_pad(2,0);assert.equal(get(26),0);
knob(7,1);assert.equal(get(6),1);
press(15);assert.equal(e.af_control_get(0),15);
knob(1,1);knob(2,55);knob(3,64);knob(4,225);
assert.equal(get(8),1);assert.equal(get(9),100);
press(15);assert.equal(e.af_control_get(0),16);knob(4,20);
e.af_key(60,110);press(7);
for(const [d,n] of [[2,24],[-3,8],[1,12],[1,16]]){
 knob(8,d);assert.equal(e.af_get(0,0,12,7),n);assert(render()>0);
}
press(7);press(14);knob(8,1);assert.equal(get(15),1);
const project=save(e);e.af_init();assert(load(e,project));assert.equal(get(15),1);
assert.equal(e.af_get(0,0,12,7),16);
assert(e.af_patch_save(0));assert(e.af_patch_confirm());
const len=e.af_patch_bytes();assert(len<=954);assert(e.af_patch_complete(e.af_patch_request_id(),1,len));
assert(e.af_patch_load(0));assert(e.af_patch_confirm());assert.equal(get(8),0);
assert(e.af_patch_load(64));assert(e.af_patch_confirm());assert(e.af_patch_complete(e.af_patch_request_id(),1,len));
assert.equal(get(8),1);assert.equal(get(6),1);
e.af_key(60,110);assert(render()>0);
press(10);press(15);knob(1,1);knob(3,-100);
for(let i=0;i<64;i++){knob(5,-15);knob(4,1);}
assert.equal(render(),0);knob(7,-1);assert.equal(get(6),0);
knob(1,-1);assert(render()>0);
console.log('Animate devices, wet playback, budgets, G8 and project/patch recall passed',len);
// Exercise the reported two-voice workload. This checks signal continuity
// and device state, not the SMK interrupt deadline.
for(let preset=0;preset<64;preset++){
 const a=await fresh();
 assert.equal(a.af_set(0,0,12,1,2),1);
 assert(a.af_patch_load(preset));assert(a.af_patch_confirm());
 assert.equal(a.af_get(0,0,12,1),2,'polyphony on preset '+preset);
 assert.equal(a.af_get(0,0,16,0),0);
 assert.equal(a.af_get(0,0,16,8),0);
 a.af_key(57,100);a.af_key(64,100);
 assert(a.af_set(0,0,6,0,1));
 let peak=0;
 for(let block=0;block<400;block++){
  a.af_render(128);
  const audio=new Float32Array(a.memory.buffer,a.af_output(),256);
  for(const x of audio)peak=Math.max(peak,Math.abs(x));
 }
 assert(peak>0&&peak<=1,'two-voice audio on preset '+preset);
}
console.log('All 64 factory presets rendered at two voices with both devices bypassed');
