/* SPDX-License-Identifier: GPL-3.0-only
 * Included by extensions.c. Advance once per control block, never per voice.
 * Effective values are transient: patch values and sequencer locks stay intact.
 */
static float slot_lfo_config[4][7],slot_lfo_value[4];
static uint32_t slot_lfo_phase[4],slot_lfo_noise[4];
int ab_slot_lfo_valid(unsigned field,float value){
 static const float hi[7]={19,4,20,1,1,7,1};
 return field<7&&value>=0&&value<=hi[field]&&
  ((field!=0&&field!=1&&field!=4&&field!=5)||value==(float)(int)value);
}
int ab_slot_lfo(unsigned slot,unsigned field,float value){
 if(slot>=4||!ab_slot_lfo_valid(field,value))return 0;
 slot_lfo_config[slot][field]=value;return 1;
}
float ab_slot_lfo_get(unsigned slot,unsigned field){return slot<4&&field<7?slot_lfo_config[slot][field]:0;}
static void slot_lfo_reset(void){
 memset(slot_lfo_config,0,sizeof slot_lfo_config);memset(slot_lfo_phase,0,sizeof slot_lfo_phase);
 memset(slot_lfo_value,0,sizeof slot_lfo_value);
 for(unsigned s=0;s<4;s++){slot_lfo_config[s][0]=4;slot_lfo_config[s][2]=1;slot_lfo_noise[s]=0x793b12a5u+s*733u;}
}
static ANIMATE_HOT void slot_lfo_tick(void){
 static const float beats[8] __attribute__((section(".slot_lfo_constants")))={.25f,.5f,1,1.333333333f,2,4,8,16};
 for(unsigned s=0;s<4;s++){
  const float*p=slot_lfo_config[s];if(p[3]==0)continue;
  float hz=p[4]?bridge_tempo/(60.f*beats[(unsigned)p[5]]):p[2];
  uint32_t offset=(uint32_t)(p[6]*2147483648.f)<<1;
  uint32_t phase=slot_lfo_phase[s]+offset;
  slot_lfo_value[s]=bridge_lfo(phase,(unsigned)p[1],slot_lfo_noise[s])*(1.f/32768.f)*p[3];
  uint32_t step=(uint32_t)(hz*(4294967296.0f*CTL/FS));
  slot_lfo_phase[s]+=step;
  if(phase+step<phase){uint32_t x=slot_lfo_noise[s];x^=x<<13;x^=x>>17;x^=x<<5;slot_lfo_noise[s]=x;}
 }
}
static ANIMATE_HOT uint32_t slot_lfo_apply(unsigned slot,float values[20],uint32_t mask){
 if(slot_lfo_config[slot][3]==0)return mask;
 static const float lo[20] __attribute__((section(".slot_lfo_constants")))={0,-48,-100,0,-1,0,0,0,0,0,0,0,0,0,.001f,0,0,0,0,0};
 static const float hi[20] __attribute__((section(".slot_lfo_constants")))={3,48,100,1,1,1,4,1,1,7,1,1,1,4,1,.95f,5,10,1,10};
 unsigned id=(unsigned)slot_lfo_config[slot][0];
 float v=bridge_clampf(values[id]+slot_lfo_value[slot]*(hi[id]-lo[id])*.5f,lo[id],hi[id]);
 if(id==0||id==6||id==8||id==9||id==13)v=(float)(int)(v+.5f);
 values[id]=v;
 if(id>=13&&id<=15)mask&=~(1u<<20);
 return mask|(1u<<id);
}
