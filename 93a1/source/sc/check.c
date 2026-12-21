// D4 standard-capacity build. See ../BUILD.md.
// D3 changes for 93a1. See ../BUILD.md.
// D2 changes for SD controller timing and fault details. See ../BUILD.md.
// D1 modification to BootMenu rev6 for 93a1. See ../BUILD.md.
static void emit(unsigned,unsigned);
static unsigned choice;
static __attribute__((target("thumb"),noinline)) void report(const char *, unsigned, unsigned);
#define LOADER
#include "expected.h"
#include "selector.h"
// SPDX-License-Identifier: AGPL-3.0-or-later
// UART1 remains configured by Hacktribe. Only write the MIDI transmit register.
typedef unsigned char byte;
#define UART(off) (*(volatile unsigned *)(0x01d0c000u+(off)))
static __attribute__((target("thumb"),noinline)) void emit(unsigned n,unsigned crc) {
 byte packet[]={240,125,68,71,44,n,crc&127,(crc>>7)&127,(crc>>14)&127,(crc>>21)&127,crc>>28,0,247};
 for(unsigned k=1;k<11;k++) packet[11]=(packet[11]-packet[k])&127;
 for(unsigned k=0;k<sizeof packet;k++){
  unsigned budget=2000000;
  while(!(UART(20)&32)) if(!--budget)return;
  UART(0)=packet[k];
 }
 // Let each checkpoint leave the UART before the next phase.
 for(unsigned t=0;t<2000000 && !(UART(20)&64);t++){}

}
#include "display.h"
static void publish(unsigned addr, unsigned size){
 unsigned end=addr+size;
 for(;addr<end;addr+=32)
  __asm__ volatile("mcr p15,0,%0,c7,c10,1"::"r"(addr):"memory");
 __asm__ volatile("mcr p15,0,%0,c7,c10,4\n mcr p15,0,%0,c7,c5,0\n mcr p15,0,%0,c7,c5,4"::"r"(0u):"memory");
}
#include "menu.h"
void heartbeat(void){
 unsigned c=~0u;
 volatile const byte *p=(volatile const byte*)0x80000000u;
 for(unsigned i=0;i<8192;i++){
  c^=p[i];
  for(int j=0;j<8;j++) c=(c>>1)^((0u-(c&1))&0xedb88320u);
 }
 emit(0,~c);
 lcd_ok=!lcd_push();emit(123,!lcd_ok);
 choice=0;
 launch_screen();
 report("READ SDSC",1,6);
 emit(114,choice);
 emit(119,1);
 unsigned lba;
 unsigned status=100;
 int ok=select_boot(&lba);
 if(!ok){sd_fast=0;emit(109,reason);report("SD RETRY",choice+1,6);ok=select_boot(&lba);}   // 58: one retry at the old slow clock

 if(ok&&image_crc!=EXPECTED_CRC){ok=0;reason=91;}
 if(ok){
  emit(119,14);
  status=101;
  emit(119,15); status=logcrc(STAGE+512,image_size)==image_crc?1:102;
 }
 if(status==1){
  emit(120,image_crc);
  extern unsigned first[],last[];
  volatile unsigned *tail=(void*)0xc0200000;
  unsigned size=(unsigned)last-(unsigned)first;
  unsigned mode;
  __asm__ volatile("mrs %0,cpsr":"=r"(mode));
  emit(118,mode&31);
  if((mode&31)==16||size>1024||!size||(size&31)){report("STOP",105,1);emit(105,~c);for(;;){}}
  tail[0]=first[0];
  if(tail[0]!=first[0]){report("STOP",104,1);emit(104,~c);for(;;){}}
  emit(117,size);
  for(unsigned j=1;j<size/4;j++)tail[j]=first[j];
  emit(119,16);
  unsigned control;
  __asm__ volatile("mrc p15,0,%0,c1,c0,0":"=r"(control));
  emit(116,control&0x1005);
  if(control&0x1005){report("STOP",107,1);emit(107,control);for(;;){}}
  if(control&0x1004)publish(0xc0200000,size);
  else __asm__ volatile("mcr p15,0,%0,c7,c10,4"::"r"(0u):"memory");
  emit(115,size);
  for(unsigned j=0;j<size/4;j++)if(tail[j]!=first[j]){report("STOP",104,1);emit(104,~c);for(;;){}}
  emit(121,image_crc);
  report("COPY SDSC APP",1,2);
  *(volatile unsigned*)0xc020fff8=lba;
  *(volatile unsigned*)0xc020fff0=image_size;*(volatile unsigned*)0xc020fff4=image_crc;
  __asm__ volatile("mov sp,%0; bx %1"::"r"(0xc0204000u),"r"(tail):"memory");
  __builtin_unreachable();
 }
 for(unsigned i=0;;i++){
  if(status==100){if(reason==70){emit(124,sector_id);emit(125,progress);}emit(126,detail);status=reason?reason:100;}
  if(!i)report("STOP",status,1);
  emit(status,~c);
  for(unsigned k=0;k<16000000;k++)__asm__ volatile("nop");
 }
}
