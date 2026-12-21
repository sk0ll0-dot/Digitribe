// D1 modification to BootMenu rev6 for 93a1. See ../BUILD.md.
// SPDX-License-Identifier: AGPL-3.0-or-later
#undef APP
#undef APP_CRC
#define APP (*(volatile unsigned*)0xc020fff0)
#define APP_CRC (*(volatile unsigned*)0xc020fff4)
#define TAIL __attribute__((section(".entryfinish"),noinline))
void note(unsigned,unsigned) __attribute__((section(".finishcode"),noinline));
TAIL __attribute__((noreturn)) void finish(void){
 volatile unsigned *dst=(void*)0x80000000, *src=(void*)0xc0210200;
 if(APP<256||APP>130560||(APP&3)){note(103,APP);for(;;){}}
 note(110,APP);
 for(unsigned i=0;i<APP/4;i++){
  dst[i]=src[i];
  if(dst[i]!=src[i]){note(106,i*4);for(;;){}}
  if((i&8191)==8191)note(111,4*i+4);
 }
 note(112,APP);
 __asm__ volatile("mcr p15,0,%0,c7,c10,4"::"r"(0u):"memory");
 unsigned crc=~0u;
 for(unsigned i=0;i<APP;i++){
  crc^=((volatile unsigned char*)dst)[i];
  for(int j=0;j<8;j++)crc=(crc>>1)^((0u-(crc&1))&0xedb88320u);
 }
 crc=~crc;
 if(crc!=APP_CRC){
  if(!(*(volatile unsigned*)0x01e26088&56)){
   *(volatile unsigned*)0x01e26090=40;
   *(volatile unsigned*)0x01e26094=16;
  }
  note(103,crc);for(;;){}}
 volatile unsigned *pass=(void*)0x8001ffc0;
 unsigned log=*(volatile unsigned*)0xc020fff8;
 pass[1]=log;pass[2]=~log;pass[0]=log?0x44543132u:0;
 for(unsigned i=0;i<3;i++){
  note(122,crc);
  for(unsigned j=0;j<2000000;j++)__asm__ volatile("nop");
 }
 if(!(*(volatile unsigned*)0x01e26088&56))
   *(volatile unsigned*)0x01e26090=56; // White immediately before app entry.
 ((void(*)(void))0x80000000)();
 for(;;){}
}
void note(unsigned k,unsigned v){
 volatile unsigned *uart=(void*)0x01d0c000;
 unsigned sum=0;
 for(unsigned i=0;i<13;i++){
  unsigned b=i==0?240:i==1?125:i==2?68:i==3?71:i==4?44:i==5?k:i<11?(v>>(7*(i-6)))&127:i==11?(-sum)&127:247;
  if(i)sum+=b;
  unsigned budget=2000000;
  while(!(uart[5]&32))if(!--budget)return;
  uart[0]=b;
 }
}
