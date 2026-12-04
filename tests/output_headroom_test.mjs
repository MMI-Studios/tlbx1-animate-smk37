import fs from 'node:fs';
import assert from 'node:assert/strict';
const bytes=fs.readFileSync(new URL('../web/animate.wasm',import.meta.url));
let worstPeak=0,worstReduction=0;
for(let preset=0;preset<22;preset++){
 const {instance:{exports:e}}=await WebAssembly.instantiate(bytes);e.af_init();
 assert.equal(e.af_patch_load(preset),1);assert.equal(e.af_patch_confirm(),1);
 assert.equal(e.af_set(0,0,12,1,8),1);
 for(const key of [48,52,55,60,64,67,72,76])e.af_key(key,127);
 let peak=0,reduction=0;
 for(let block=0;block<2800;block++){
  e.af_render(32);
  for(const v of new Float32Array(e.memory.buffer,e.af_output(),64)){assert.ok(Number.isFinite(v)&&Math.abs(v)<=1);peak=Math.max(peak,Math.abs(v));}
  reduction=Math.max(reduction,e.af_get(0,0,12,3));
 }
 worstPeak=Math.max(worstPeak,peak);worstReduction=Math.max(worstReduction,reduction);
 console.log(`Preset ${preset}: 8 held notes peak ${(20*Math.log10(peak)).toFixed(2)} dBFS; sampled limiter reduction ${reduction.toFixed(1)}%`);
}
console.log(`Worst peak ${(20*Math.log10(worstPeak)).toFixed(2)} dBFS; sampled reduction ${worstReduction.toFixed(1)}%`);
const {instance:{exports:e}}=await WebAssembly.instantiate(bytes);e.af_init();
e.af_control_set(0,7);e.af_control_set(7,0);
e.af_encoder(2,-1);assert.equal(e.af_get(0,0,12,2),0);
e.af_encoder(2,1);assert.equal(e.af_get(0,0,12,2),1);
console.log('GLOBE Audio K3 toggles the actual limiter state.');
