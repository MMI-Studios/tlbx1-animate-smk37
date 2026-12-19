/* SPDX-License-Identifier: GPL-3.0-only */
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "runtime.h"
#include "patch.h"
#include "baseline/bridge.h"
static uint32_t checksum(const unsigned char*b,unsigned n){uint32_t h=2166136261u;for(unsigned i=0;i<n;i++)h=(h^(i>=12&&i<16?0:b[i]))*16777619u;return h;}
static void rehash(unsigned char*b,unsigned n){uint32_t h=checksum(b,n);memcpy(b+12,&h,4);}
static uint32_t render(void){int32_t pcm[64];uint32_t h=2166136261u;af_key(60,100);for(unsigned b=0;b<1400;b++){af_render_q15(pcm,32);for(unsigned i=0;i<64;i++){assert(pcm[i]>=-32768&&pcm[i]<=32767);h=(h^(uint32_t)pcm[i])*16777619u;}}return h;}
static void button(unsigned b){af_button(b,1,0);af_button(b,0,1);}
static void project_load(unsigned char*b,unsigned size){assert(af_project_begin(size));for(unsigned at=0;at<size;){unsigned n=size-at>1024?1024:size-at;memcpy(af_project_buffer(),b+at,n);assert(af_project_write(at,n));at+=n;}assert(af_project_commit());}
int main(int argc,char**argv){
 if(argc>1){af_init();if(argv[1][0]=='d')for(unsigned s=0;s<4;s++){assert(af_set(0,s,AC_D_MOD,24,14));assert(af_set(0,s,AC_D_MOD,26,17));assert(af_set(0,s,AC_D_MOD,30,.33f));}printf("%u\n",render());return 0;}
 af_init();assert(!af_set(0,0,AC_D_MOD,24,20));assert(!af_set(0,0,AC_D_MOD,25,1.5f));assert(!af_set(0,0,AC_D_MOD,27,-1));assert(!af_set(0,0,AC_D_MOD,26,21));
 af_button(AC_SHIFT,1,0);button(AC_PARA);af_button(AC_SHIFT,0,2);button(AC_LEFT);
 assert(af_control_get(8)==3&&af_control_get(0)==AC_VIEW_MOD);
 assert(af_set(0,0,AC_D_MOD,26,8.41f));af_encoder(2,10);
 assert(af_get(0,0,AC_D_MOD,26)>9.409f&&af_get(0,0,AC_D_MOD,26)<9.411f);
 af_button(AC_SHIFT,1,0);af_encoder(2,1);
 assert(af_get(0,0,AC_D_MOD,26)>9.419f&&af_get(0,0,AC_D_MOD,26)<9.421f);
 af_encoder(2,-1);af_button(AC_SHIFT,0,1);af_encoder(2,-10);
 assert(af_get(0,0,AC_D_MOD,26)>8.409f&&af_get(0,0,AC_D_MOD,26)<8.411f);
 af_encoder(2,1000);assert(af_get(0,0,AC_D_MOD,26)==20);
 af_button(AC_SHIFT,1,0);af_encoder(2,-3000);assert(af_get(0,0,AC_D_MOD,26)==0);af_button(AC_SHIFT,0,1);
 af_pad(2,1);af_pad(2,0);assert(af_control_get(2)==2&&af_control_get(8)==3&&af_control_get(0)==AC_VIEW_MOD);
 af_encoder(3,25);assert(af_get(0,2,AC_D_MOD,27)==.25f&&af_get(0,0,AC_D_MOD,27)==0&&af_patch_dirty());
 assert(!strcmp(af_value(0,2,AC_D_MOD,24),"PAN"));
 /* Four independent configurations survive patch and browser project storage. */
 assert(af_get(0,0,AC_D_GLOBAL,2)==1);
 assert(af_set(0,0,AC_D_GLOBAL,2,0));
 for(unsigned s=0;s<4;s++){assert(af_set(0,s,AC_D_MOD,24,4+s));assert(af_set(0,s,AC_D_MOD,27,.1f*(s+1)));}
 unsigned char patch[1024];unsigned n=af_patch_export(patch,sizeof patch);assert(n&&n<=1024);
 unsigned size=af_project_size();unsigned char*project=malloc(size);assert(project);
 for(unsigned at=0;at<size;){unsigned k=size-at>1024?1024:size-at;assert(af_project_read(at,k)==k);memcpy(project+at,af_project_buffer(),k);at+=k;}
 af_init();assert(af_patch_import(patch,n));assert(af_get(0,0,AC_D_GLOBAL,2)==0);for(unsigned s=0;s<4;s++)assert(af_get(0,s,AC_D_MOD,27)==.1f*(s+1));
 af_init();project_load(project,size);assert(af_get(0,0,AC_D_GLOBAL,2)==0);for(unsigned s=0;s<4;s++)assert(af_get(0,s,AC_D_MOD,24)==4+s);assert(af_control_get(8)==3);free(project);
 {unsigned char old[1024];memcpy(old,patch,n);unsigned version=4,bytes=n-84-4;memcpy(old+4,&version,4);memcpy(old+8,&bytes,4);rehash(old,bytes);assert(af_patch_import(old,bytes));assert(af_get(0,0,AC_D_GLOBAL,2)==1);}
 /* All old patch schemas migrate with new modulation disabled. */
 for(unsigned version=1;version<=3;version++){unsigned char old[1024];memcpy(old,patch,n);unsigned bytes=n-84-116-(version==1?20:version==2?4:0);memcpy(old+4,&version,4);memcpy(old+8,&bytes,4);rehash(old,bytes);assert(af_patch_import(old,bytes));for(unsigned s=0;s<4;s++)assert(af_get(0,s,AC_D_MOD,27)==0);}
 /* A corrupt but checksummed LFO is rejected before changing the patch. */
 float invalid=25;memcpy(patch+n-84-116,&invalid,4);rehash(patch,n);assert(!af_patch_import(patch,n));
 /* Each target renders bounded audio without modifying any base control. */
 for(unsigned target=0;target<20;target++){
  af_init();float base[4][20];for(unsigned s=0;s<4;s++)for(unsigned p=0;p<20;p++)base[s][p]=af_get(0,s,AC_D_PARAM,p);
  assert(af_set(0,0,AC_D_MOD,24,target));assert(af_set(0,0,AC_D_MOD,26,3));assert(af_set(0,0,AC_D_MOD,27,.8f));render();
  for(unsigned s=0;s<4;s++)for(unsigned p=0;p<20;p++)assert(base[s][p]==af_get(0,s,AC_D_PARAM,p));
 }
 /* Pan modulation actually moves the output through both stereo balances. */
 af_init();assert(af_set(0,0,AC_D_MOD,0,0)&&af_set(0,0,AC_D_MOD,8,0));assert(af_set(0,0,AC_D_MOD,27,1));assert(af_set(0,0,AC_D_MOD,26,2));af_key(60,100);
 int left=0,right=0;int32_t pcm[64];for(unsigned b=0;b<1400;b++){af_render_q15(pcm,32);int64_t l=0,r=0;for(unsigned i=0;i<64;i+=2){l+=(int64_t)pcm[i]*pcm[i];r+=(int64_t)pcm[i+1]*pcm[i+1];}if(l>r*2)left=1;if(r>l*2)right=1;}assert(left&&right);
 puts("PASS slot LFO: disabled PCM, controls, independent persistence, v1-v3 migration, bounded targets and stereo movement");
}
