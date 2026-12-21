// SPDX-License-Identifier: AGPL-3.0-or-later
// LCD page protocol adapted from bangcorrupt/Freetribe dev_lcd.c.
// Use only the inherited SPI0 master configuration. No pin or clock changes.
// Boot Menu 01 rev2: drawn live from a frame buffer with a built-in 5x7 font.
#include "font.h"
#define SPI(off) DTREG(SOC_SPI_0_REGS+(off))
#define THUMB __attribute__((target("thumb"),noinline))
static unsigned char frame[1024];
static unsigned lcd_ok;
static THUMB void cls(void){for(unsigned i=0;i<1024;i++)frame[i]=0;}
// Text on page row 0-7 from column x. inv: white cell, black text.
static THUMB void text(unsigned row,unsigned x,const char *s,unsigned inv){
 for(;*s&&x<=122;s++,x+=6){
  char c=*s;if(c>='a'&&c<='z')c-=32;
  unsigned g=0;while(font_chars[g]&&font_chars[g]!=c)g++;
  if(!font_chars[g])g=sizeof font_chars-2;
  for(unsigned k=0;k<6;k++)frame[row*128+x+k-(inv?1:0)]=(k<5?font_cols[g*5+k]:0)^(inv?127:0);
 }
}
static THUMB unsigned lcd_push(void){
 if((DTREG(SOC_PSC_0_REGS+0x128)&1)||(DTREG(SOC_PSC_0_REGS+0x810)&0x103f)!=0x1003)return 1;
 if((SPI(4)&0x1010103)!=0x1000003)return 2;
 if((SPI(0x50)&31)!=8 || !(SPI(0x4c)&1))return 3;
 if(DTREG(SOC_GPIO_0_REGS+0xb0)&2)return 4;
 unsigned cs=((SPI(0x4c)^1)&255)<<16;
 unsigned budget=3000000;
 while(SPI(16)&256){if(!--budget)return 5;(void)SPI(64);}
 for(unsigned page=0;page<8;page++){
  unsigned char cmd[]={0xb0|page,0x40,0x10,0};
  for(unsigned data=0;data<2;data++){
   unsigned len=data?128:4;
   DTREG(SOC_GPIO_0_REGS+(data?0xb8:0xbc))=2;
   for(unsigned j=0;j<len;j++){
    while(!(SPI(16)&512))if(!--budget)return 6;
    unsigned v=data?frame[page*128+j]:cmd[j];
    SPI(60)=cs|(j+1<len?0x10000000:0)|v;
    while(!(SPI(16)&512))if(!--budget)return 7;
    for(unsigned t=0;t<512;t++)__asm__ volatile("nop");
    if(SPI(16)&256)(void)SPI(64);
   }
  }
 }
 return 0;
}
// LCD backlight GP6[3..5] = R,G,B (Freetribe dev_lcd_set_backlight), banks 6/7
// SET 0x90, CLR 0x94. Only touched when the KORG firmware left them outputs.
static void backlight(unsigned rgb){
 if(DTREG(SOC_GPIO_0_REGS+0x88)&(7u<<3))return;
 DTREG(SOC_GPIO_0_REGS+0x90)=(rgb&7)<<3;
 DTREG(SOC_GPIO_0_REGS+0x94)=(~rgb&7)<<3;
}
#define YELLOW 3
#define CYAN 6
