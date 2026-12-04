/* SPDX-License-Identifier: GPL-3.0-only */
#include <assert.h>
#include <stdio.h>
#include "runtime.h"
#include "baseline/bridge.h"
#include "patch.h"
static void block(void){int32_t pcm[64];af_render_q15(pcm,32);}
int main(void){
 af_init();af_control_set(0,AC_VIEW_PARAM);af_control_set(2,3);
 float previous=-1,untouched[3];for(unsigned s=0;s<3;s++)untouched[s]=af_get(0,s,AC_D_PARAM,19);
 for(unsigned value=0;value<128;value++){
  af_fader(3,value);float seconds=af_get(0,3,AC_D_PARAM,19);
  assert(seconds>previous&&seconds<=10);previous=seconds;
  for(unsigned s=0;s<3;s++)assert(af_get(0,s,AC_D_PARAM,19)==untouched[s]);
 }
 af_fader(3,32);assert(af_get(0,3,AC_D_PARAM,19)>.159f&&af_get(0,3,AC_D_PARAM,19)<.161f);
 af_fader(3,64);assert(af_get(0,3,AC_D_PARAM,19)>1.27f&&af_get(0,3,AC_D_PARAM,19)<1.29f);
 for(unsigned f=0;f<3;f++){af_fader(f,64);float top=f==0?5.f:f==1?10.f:1.f;assert(af_get(0,3,AC_D_PARAM,16+f)==top*(64.f/127.f));}
 /* Full-sustain release reaches silence at the selected time, not maximum. */
 const unsigned positions[]={0,16,32,64,96,127};
 for(unsigned k=0;k<6;k++){
  af_init();af_control_set(0,AC_VIEW_PARAM);af_control_set(2,3);
  for(unsigned s=0;s<4;s++){af_set(0,s,AC_D_PARAM,16,0);af_set(0,s,AC_D_PARAM,17,0);af_set(0,s,AC_D_PARAM,18,1);af_set(0,s,AC_D_PARAM,19,0);}
  af_fader(3,positions[k]);float seconds=af_get(0,3,AC_D_PARAM,19);
  af_key(60,100);for(unsigned b=0;b<20;b++)block();af_key(60,0);
  unsigned frames=0;while(ab_active()&&frames<450000){block();frames+=32;}
  assert(!ab_active());float error=(float)frames/44100.f-seconds;
  assert(error>-.003f&&error<.003f);
  printf("Release fader %u: %.4f seconds, voice ended %.4f seconds\n",positions[k],seconds,(float)frames/44100.f);
 }
 unsigned char patch[1024];af_set(0,3,AC_D_PARAM,19,.373f);unsigned n=af_patch_export(patch,sizeof patch);assert(n);af_fader(3,127);assert(af_patch_import(patch,n));assert(af_get(0,3,AC_D_PARAM,19)==.373f);
 puts("Release: monotonic full range, selected-slot isolation, ADS unchanged, measured timing and patch precision passed.");
}
