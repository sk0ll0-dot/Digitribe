// SPDX-License-Identifier: AGPL-3.0-or-later
// Build 55: DGTAPP.BIN is either one 128 KB slot (legacy) or two (A/B, 256 KB).
// Each slot: DGT1 header (magic, 0x80000000, size, crc, ~crc, generation), body.
// The newest valid slot wins; a damaged slot falls back to the other one.
// No CRC is pinned in the selector any more, so USB updates need no new selector.
#define STAGE ((unsigned char*)0xc0210000)
#define SLOT 131072u

static __attribute__((target("thumb"),noinline)) int slot_ok(const unsigned char *s){
 unsigned n=le(s+8),c=le(s+12);
 if(le(s)!=0x31544744||le(s+4)!=0x80000000||n<256||n>130560||(n&3)||le(s+16)!=~c||le(s+512)!=0xe59f009c)return 0;
 for(unsigned i=24;i<512;i++)if(s[i])return 0;
 for(unsigned i=512+n;i<SLOT;i++)if(s[i])return 0;
 return logcrc(s+512,n)==c;
}
static int load_app(unsigned fat,unsigned sz,unsigned nf,unsigned data,unsigned sp,
                    unsigned count,unsigned cl,unsigned char *buf,unsigned bytes){
 unsigned pos=0;
 while(pos<bytes/512){
  if(cl-2>=count)return 0;
  unsigned next=0;
  for(unsigned i=0;i<nf;i++){
   if(!block_read(fat+i*sz+cl/128,buf))return 0;
   unsigned v=le(buf+4*(cl%128))&0xfffffff;
   if(i&&v!=next)return 0;
   next=v;
  }
  for(unsigned j=0;j<sp;j++,pos++){
   if(!block_read(data+(cl-2)*sp+j,STAGE+pos*512))return 0;
   unsigned sh=bytes>SLOT?6:5;if(!((pos+1)&((1u<<sh)-1)))emit(119,6+(pos>>sh));
  }
  cl=next;
 }
 reason=87;detail=le(STAGE);if(cl<0xffffff8)return 0;
 unsigned a=slot_ok(STAGE),b=bytes>SLOT&&slot_ok(STAGE+SLOT);
 reason=88;if(!a&&!b)return 0;
 image_slot=b&&(!a||(int)(le(STAGE+SLOT+20)-le(STAGE+20))>0);
 if(image_slot)for(unsigned i=0;i<SLOT;i+=4)*(unsigned*)(STAGE+i)=*(unsigned*)(STAGE+SLOT+i);
 image_size=le(STAGE+8);image_crc=le(STAGE+12);detail=image_slot;
 return 1;
}
