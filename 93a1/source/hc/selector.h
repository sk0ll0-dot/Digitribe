// D1 modification to BootMenu rev6 for 93a1. See ../BUILD.md.
// SPDX-License-Identifier: AGPL-3.0-or-later
#include <stdint.h>
static __attribute__((target("thumb"),noinline)) void copy4(void *d,const void *s,unsigned n){
 unsigned char *p=d;const unsigned char *q=s;while(n--)*p++=*q++;
}
#define memcpy copy4
#include "mmc.h"
#undef memcpy
static unsigned le(const unsigned char *p){
 return p[0]|(p[1]<<8)|(p[2]<<16)|((unsigned)p[3]<<24);
}
static unsigned short h(const unsigned char *p){return p[0]|(p[1]<<8);}
// Limited FAT32 search. Root directory only. Reject ambiguity or exhaustion.
static unsigned image_size,image_crc,image_slot;
#include "log.h"
#ifdef LOADER
#include "app.h"
#endif
static __attribute__((target("thumb"),noinline)) unsigned select_boot(unsigned *log){
 *log=0;
#ifdef LOADER
 unsigned app=0,app_bytes=0;
#endif
 unsigned dir=0,invalid=0;
 unsigned char buf[512];
 unsigned base=0,limit=~0u,file=0;
 if(!card_init())return 0; emit(119,2); if(!block_read(0,buf))return 0;emit(119,3); detail=h(buf+510);if(detail!=0xaa55)FAIL(75);
 if(h(buf+11)!=512||!buf[13]||h(buf+17)||!le(buf+36)){
  detail=buf[450];if(buf[450]!=11&&buf[450]!=12)FAIL(76);
  base=le(buf+454);limit=le(buf+458);
  if(!base||!limit||base>~0u-limit||!block_read(base,buf))return 0;
 }
 unsigned sp=buf[13],res=h(buf+14),nf=buf[16],sz=le(buf+36),tot=le(buf+32),root=le(buf+44);
 reason=77;if(h(buf+510)!=0xaa55||h(buf+11)!=512||h(buf+17)||h(buf+22)||!sp||sp>128||(sp&(sp-1))||
    !res||!sz||!tot||tot>limit||(nf!=1&&nf!=2)||sz>(tot-1)/2||res>=tot-nf*sz||(buf[40]&128))return 0;
 unsigned fat=base+res,data=fat+nf*sz,clusters=tot-res-nf*sz; for(unsigned x=sp;x>1;x>>=1)clusters>>=1;
 reason=78;if(clusters<65525||clusters>0xfffffed||sz<(clusters+129)/128)return 0;
 unsigned budget=128;
 report("FIND FILES",choice+1,6);emit(119,4);reason=79;while(root<0xffffff8){
  if(root-2>=clusters)return 0;
  for(unsigned j=0;j<sp;j++){
   if(!budget--||!block_read(data+(root-2)*sp+j,buf))return 0;
   for(unsigned k=0;k<512;k+=32){
    unsigned char *e=buf+k;
    if(!e[0])goto found;
#ifdef LOADER
    unsigned safe=0;while(safe<11&&e[safe]=="DGTSAFE TXT"[safe])safe++;
    if(safe==11)FAIL(80);
    unsigned m=0;while(m<11&&e[m]==((m==2&&choice)?49+choice:"DGTAPP  BIN"[m]))m++;
    if(m==11){reason=81;
     app_bytes=le(e+28);
     if(app||(e[11]&0x18)||(app_bytes!=131072&&app_bytes!=262144))return 0;
     app=((unsigned)h(e+20)<<16)|h(e+26);
     if(app-2>=clusters)return 0;reason=79;
    }
#endif
    unsigned match=0;
    while(match<11&&e[match]=="DGTLOG     "[match])match++;
    if(match==11){
     if(dir||(e[11]&0x1f)!=0x10)invalid=1;
     dir=((unsigned)h(e+20)<<16)|h(e+26);
     if(dir-2>=clusters)invalid=1;
    }
    unsigned i=0;
    while(i<11&&e[i]=="DIGIBOOTDGT"[i])i++;
    if(i!=11)continue;
    if(file||(e[11]&0x18)||le(e+28)!=512)return 0;
    file=((unsigned)h(e+20)<<16)|h(e+26);
    if(file-2>=clusters)return 0;
   }
  }
  if(!block_read(fat+root/128,buf))return 0;
  root=le(buf+4*(root%128))&0xfffffff;
 }
found:
 reason=83;if(!file)FAIL(82);if(!file||!last_cluster(fat,sz,nf,file,buf))return 0;
 if(!block_read(data+(file-2)*sp,buf))return 0;
 for(unsigned i=0;i<512;i++)if(buf[i]!=(i<16?"DIGITRIBE-S35-01"[i]:0))return 0;
 if(dir&&!invalid){
  report("CHECK LOG",choice+1,6);
  *log=locate(fat,sz,nf,data,sp,clusters,dir,file,buf);
  if(*log && (!block_read(*log+1,buf)||!blank(buf,1))) *log=0;
 }
#ifdef LOADER
 reason=86;if(!app)FAIL(85);report("READ APP",choice+1,6);emit(119,5);if(!load_app(fat,sz,nf,data,sp,clusters,app,buf,app_bytes)){*log=0;return 0;}
#endif
 return 1;
}
