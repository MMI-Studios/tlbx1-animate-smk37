/* SPDX-License-Identifier: GPL-3.0-only */
#include "devices.h"
#include "g8.inc"
#include "granulator.inc"
unsigned af_budget(void){return budget;}
void af_budget_set(unsigned n){budget=n;}
void af_devices_factory(unsigned id){devices_reset();g8_factory(id);}
void af_devices_save(af_devices*d){
 memcpy(d->gate,g8,sizeof g8);memcpy(d->grain,gr,sizeof gr);
}
int af_devices_valid(const af_devices*d){
 for(unsigned i=0;i<68;i++)if(!g8_valid(i,d->gate[i]))return 0;
 for(unsigned i=0;i<GR_COUNT;i++)if(!gr_valid(i,d->grain[i]))return 0;
 return 1;
}
void af_devices_load(const af_devices*d){
 devices_reset();
 if(d){memcpy(g8,d->gate,sizeof g8);memcpy(gr,d->grain,sizeof gr);}
}
static inline __attribute__((always_inline)) unsigned gate_step(void){return 661500u/af.project.sequence.bpm;}
/* Preserve the mono FX input and slot pan offsets. Convert to Q15 with
 * headroom, then return common signal to the sends and differences to dry. */
static __attribute__((section(".device_text"),noinline)) void insert_audio(int32_t*b,int32_t*l,int32_t*r,unsigned n){
 if(gr[GR_ON]&&history)gr_process(b,l,r,n);
 if(!g8[1])g8_process(b,n,gate_step(),l,r);
}
static void device_edit(unsigned k,int d){
 if(!d)return;
 if(af.ui.view==AC_VIEW_G8){
  if(k==6){g8[1]=d>0;af_patch_changed();}
  else g8_edit(k,d);
 }else gr_edit((af.ui.view==AC_VIEW_BUS?8:0)+k,d);
}
static float device_get(unsigned i){
 if(i>=8&&i<22){unsigned p=i-8;return (int)gr[p]*(p==GR_SIZE?2:1)-(p==GR_PITCH?36:0);}
 switch(i){
 case 0:return g8[0];case 1:return 1u<<g8[2];case 2:return g8[3];
 case 3:return g8_sel+1;case 4:return g8[4+g8_sel];case 5:return 1+g8_sel/16;case 6:return g8[1];
 case 22:return g8_head;
 default:return i>=24&&i<40?g8[4+(g8_sel&48)+i-24]:0;
 }
}
