// SPDX-License-Identifier: AGPL-3.0-or-later
// D4. Shared between SD menu and 93a1. Standard capacity only.
// Called after the original board pin, clock and controller setup.
#define COMMAND(c,a) sd_cmd((c),(a),&r,0)
static PART unsigned identify(void) {
 uint32_t r,ocr=0x40ff8000u;
 if(!COMMAND(0x4000,0)||!COMMAND(0,0))return 0;
 if(COMMAND(0x208,0x1aa)){
  if((r&4095)!=0x1aa)return 0;
 }else{
  // Only legacy response timeout can take this path.
  if(reason!=69||(detail&0xf8)!=16)return 0;
  ocr=0x00ff8000u;
 }
 for(unsigned i=0;i<1024;i++){
  if(!COMMAND(0x237,0)||!(r&32)||!COMMAND(0x629,ocr))return 0;
  if(r&0x80000000u)break;
 }
 // Reject any unready or high-capacity response.
 if((r>>30)!=2)return 0;
 return COMMAND(0x402,0);
}
ENTRY int standard_init(void){
 uint32_t r;
 sectors=0;
 if(!identify())return 0;
 if(!COMMAND(0x203,0))return 0;
 rca=r&0xffff0000u;
 if(!rca)return 0;
 // Independent check of CSD v1 and its physical capacity before addressing.
 if(!COMMAND(0x409,rca)||(r>>30)!=0)return 0;
 unsigned h=SDREG(MMCRSP45),l=SDREG(MMCRSP23);
 unsigned len=(h>>16)&15;
 if(len<9||len>11)return 0;
 unsigned n=(((h&1023)<<2)|(l>>30))+1;
 n<<=len+((l>>15)&7)-7;
 if(n<65525||n>4194304u)return 0;
 if(!COMMAND(0x307,rca)||(r&0xfdffe008u))return 0;
 if(!COMMAND(0x210,512)||(r&0xfdffe008u))return 0;
 sectors=n;
 reason=0;
 return 1;
}
#undef COMMAND
