import fs from 'node:fs';
import assert from 'node:assert/strict';
import {factoryNames} from '../web/factory-names.js';
const {instance:{exports:e}}=await WebAssembly.instantiate(fs.readFileSync(new URL('../web/animate.wasm',import.meta.url)));
e.af_init();
const pad=n=>{e.af_pad(n,1);e.af_pad(n,0);};
const button=n=>{e.af_button(n,1,0);e.af_button(n,0,1);};
assert.equal(factoryNames.length,64);
assert.equal(new Set(factoryNames).size,64);
button(8);
for(let bank=0;bank<8;bank++){
 pad(3);assert.equal(e.af_control_get(0),13);pad(bank<4?bank:bank+4);
 assert.equal(e.af_patch_selection(),bank*16);
 e.af_encoder(0,100);assert.equal(e.af_patch_selection(),bank*16+15);
 e.af_encoder(0,-100);assert.equal(e.af_patch_selection(),bank*16);
}
for(let bank=0;bank<4;bank++)e.af_patch_slots_bank(bank,1<<bank);
for(let slot=0;slot<64;slot++){
 assert.equal(e.af_patch_select(64+slot),1);
 assert.equal(e.af_patch_occupied(),+(slot%16===Math.floor(slot/16)));
}
for(let slot=0;slot<64;slot++){
 assert.equal(e.af_patch_save(slot),1);assert.equal(e.af_patch_confirm(),1);
 assert.equal(e.af_patch_slot(),slot);assert.ok(e.af_patch_bytes()<=954);
 assert.equal(e.af_patch_complete(e.af_patch_request_id(),1,e.af_patch_bytes()),1);
 assert.equal(e.af_patch_occupied(),1);
}
assert.equal(e.af_patch_save(64),0);assert.equal(e.af_patch_select(128),0);
e.af_patch_select(0);pad(2);assert.equal(e.af_control_get(0),13);
pad(0);assert.equal(e.af_control_get(0),13);pad(11);assert.equal(e.af_patch_selection(),112);
console.log('PASS WASM: eight banks,64 user destinations, four occupancy masks, protected factory saving and unique factory names.');
