// D3 changes for 93a1. See ../BUILD.md.
// D2 changes for SD controller timing and fault details. See ../BUILD.md.
// D1 modification to BootMenu rev6 for 93a1. See ../BUILD.md.
static void emit(unsigned,unsigned);
static unsigned choice;
static __attribute__((target("thumb"),noinline)) void report(const char *, unsigned, unsigned);
#define LOADER
#include "selector.h"
// SPDX-License-Identifier: AGPL-3.0-or-later
// UART1 remains configured by Hacktribe. Only write the MIDI transmit register.
typedef unsigned char byte;
extern void note(unsigned,unsigned);
#define UART(off) (*(volatile unsigned *)(0x01d0c000u+(off)))
static __attribute__((target("thumb"),noinline)) void emit(unsigned n,unsigned crc) {
 note(n,crc);
 // Let each checkpoint leave the UART before the next phase.
 for(unsigned t=0;t<2000000 && !(UART(20)&64);t++){}

}
#include "display.h"
extern unsigned current_mode(void),control_reg(void);
extern void drain_writes(void);
extern __attribute__((noreturn)) void enter_tail(unsigned,volatile unsigned *);
#include "menu.h"
THUMB void heartbeat(void){
 unsigned c=~logcrc((const byte*)0x80000000u,8192);
 emit(0,~c);
 lcd_ok=!lcd_push();emit(123,!lcd_ok);
 choice=choose();emit(114,choice);
 emit(119,1);
 unsigned lba;
 unsigned status=100;
 int ok=select_boot(&lba);
 if(!ok){sd_fast=0;emit(109,reason);report("SD RETRY",choice+1,6);ok=select_boot(&lba);}   // 58: one retry at the old slow clock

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
  unsigned mode=current_mode();
  emit(118,mode&31);
  if((mode&31)==16||size>1024||!size||(size&31)){report("STOP",105,1);emit(105,~c);for(;;){}}
  tail[0]=first[0];
  if(tail[0]!=first[0]){report("STOP",104,1);emit(104,~c);for(;;){}}
  emit(117,size);
  for(unsigned j=1;j<size/4;j++)tail[j]=first[j];
  emit(119,16);
  unsigned control=control_reg();
  emit(116,control&0x1005);
  if(control&0x1005){report("STOP",107,1);emit(107,control);for(;;){}}
  drain_writes();
  emit(115,size);
  for(unsigned j=0;j<size/4;j++)if(tail[j]!=first[j]){report("STOP",104,1);emit(104,~c);for(;;){}}
  emit(121,image_crc);
  report(lba?"COPY APP  LOG ARMED":"COPY APP  NO LOG",choice+1,2);
  *(volatile unsigned*)0xc020fff8=lba;
  *(volatile unsigned*)0xc020fff0=image_size;*(volatile unsigned*)0xc020fff4=image_crc;
  enter_tail(0xc0204000u,tail);
 }
 for(unsigned i=0;;i++){
  if(status==100){if(reason==70){emit(124,sector_id);emit(125,progress);}emit(126,detail);status=reason?reason:100;}
  if(!i)report("STOP",status,1);
  emit(status,~c);
  for(unsigned k=0;k<16000000;k++)__asm__ volatile("nop");
 }
}
