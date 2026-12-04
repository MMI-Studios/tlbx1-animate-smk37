/* SPDX-License-Identifier: GPL-3.0-only */
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include "../src/baseline/bridge.c"
static long long probe(unsigned enabled,int loud){
 ab_init();assert(ab_limiter(enabled));dc_l=dc_r=dce_l=dce_r=0;
 long long energy=0;
 for(unsigned i=0;i<44100;i++){
  int32_t l=(i&32)?loud:-loud,r=(i&32)?2000:-2000;
  master_out(&l,&r);
  assert(l>=-32768&&l<=32767&&r>=-32768&&r<=32767);
  if(i>22050)energy+=(long long)r*r;
 }
 return energy;
}
int main(void){
 long long alone=probe(0,0),bypass=probe(0,100000),limited=probe(1,100000);
 assert(alone==bypass);assert(limited<alone/4);assert(ab_limiter_reduction()>.5f);
 assert(ab_limiter(0));assert(ab_limiter_reduction()==0);assert(!ab_limiter(2));
 assert(probe(1,2000)==alone);
 printf("Limiter: linked ducking reproduced; bypass preserves quiet channel; bounded output and low-level transparency passed.\n");
 return 0;
}
