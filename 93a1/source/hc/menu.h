#include "splash.h"
// D3 changes for 93a1. See ../BUILD.md.
// D2 changes for SD controller timing and fault details. See ../BUILD.md.
// D1 modification to BootMenu rev6 for 93a1. See ../BUILD.md.
// SPDX-License-Identifier: AGPL-3.0-or-later
// D1 diagnostic. Loader only reads. The launched app may write its reserved log.
// Pad 1-8: start that app now. Any other button, pad or the encoder moves the
// cursor and restarts the countdown. No input for 4 s: the app under the cursor
// (pad 1, Digitribe, at power-on).
// Panel MCU on UART0 (115200, 5-byte Freetribe messages). rev4: UART0 set up
// as Freetribe does and the MCU start message 0x80 sent, so the panel talks
// even when the KORG firmware left it idle. A knob picks the app.
// (rev2 notes: rev2: UART0 EDMA events off so the bytes are not taken by DMA,
// pads accepted as TRIGGER (4) or continuous KNOB (2, id >= 0x11), Time from TMR0, run free at 24 MHz; the app resets it.
#include "labels.h"
#define PANEL(n) DTREG(SOC_UART_0_REGS+(n))
#define T0(off) DTREG(0x01C20000u+(off))
#define TICKS_S 24000000u
static unsigned char key_msg[5];
static unsigned key_n,key_gap;
// 0: nothing. 1-8: pad. 9: next (dial forward, other key). 10: previous (dial back).
// 16-23: knob at app 1-8. 24: PLAY = OK.
static THUMB unsigned key_poll(void){
 unsigned hit=0;
 if(++key_gap>200000)key_n=0;
 for(unsigned guard=0;guard<64&&(PANEL(20)&1);guard++){
  unsigned b=PANEL(0)&255;

  if(key_gap>20000)key_n=0;
  key_gap=0;key_msg[key_n++]=b;
  if(key_n==5){
   unsigned t=key_msg[0],id=key_msg[1];key_n=0;
   if(t==4&&key_msg[4])hit=id<8?id+1:9;
   else if(t==2&&id>=0x11&&key_msg[4])hit=id<0x19?id-0x10:9;
   else if(t==2&&id<0x11)hit=16+(key_msg[3]>>5);
   else if(t==0&&id==2&&key_msg[2])hit=24;                 // PLAY: OK
   else if(t==1&&key_msg[3])hit=(key_msg[3]&128)?10:9;     // dial: back / forward
   else if(t==0&&key_msg[2])hit=9;
  }
 }
 return hit;
}

static THUMB void menu_draw(unsigned sel,unsigned left){
 if(!lcd_ok)return;
 char s[22];
 cls();
 text(0,40,"DIGIBOOT",0);
 for(unsigned i=0;i<128;i++)frame[i]^=127;   // Digitribe title bar
 text(1,4,"PAD OR KNOB AND PLAY",0);
 for(unsigned i=0;i<8;i++){
  unsigned x=(i&1)*64+2,row=2+(i>>1);
  s[0]='1'+i;s[1]=0;text(row,x,s,i==sel);text(row,x+8,labels[i],0);
 }
 s[0]=48+left;s[1]=0;
 text(7,61,s,0);
 lcd_push();
}
static THUMB void hexfield(char *p,unsigned v,unsigned len){
 while(len){p[--len]="0123456789ABCDEF"[v&15];v>>=4;}
}
static THUMB void fault_rows(unsigned i){
 unsigned f=fault[i];
 if(!f)return;
 unsigned c=f>>24;
 char line[16];copy4(line,"1 CMD00 ST 0000",16);
 line[0]+=i;
 while(c>=10){line[5]++;c-=10;}
 line[6]+=c;
 hexfield(line+11,f,4);
 text(3+i*2,1,line,0);
 char arg[15];copy4(arg,"  ARG 00000000",15);
 hexfield(arg+6,address[i],8);
 text(4+i*2,1,arg,0);
}
static THUMB void report(const char *msg,unsigned n,unsigned rgb){
 backlight(rgb);
 if(!lcd_ok)return;
 char digits[4]="000";
 unsigned code=n;
 while(n>=100){digits[0]++;n-=100;}
 while(n>=10){digits[1]++;n-=10;}
 digits[2]+=n;
 cls();
 if(rgb==1 && code==89){
  text(0,1,"DIGIBOOT STOP 089",0);
  text(2,1,"NO HC MODE",0);
  text(4,1,"ACMD41 RESPONSE",0);
  char reply[9];hexfield(reply,address[1],8);reply[8]=0;
  text(6,1,reply,0);
 }else if(rgb==1 && (fault[0]||fault[1])){
  text(0,1,"DIGIBOOT STOP",0);text(0,85,digits,0);
  text(1,1,"SD CONTROLLER",0);
  fault_rows(0);fault_rows(1);
 }else{text(1,1,"DIGIBOOT",0);text(3,1,code>=76&&code<=78?"STOP CHECK FAT32":msg,0);text(5,1,digits,0);}
 lcd_push();
}
static THUMB unsigned choose(void){
 // KORG may read the panel UART through EDMA3 CC0 events 8/9: stop that.

 DTREG(0x01c01028)=3u<<8;DTREG(0x01c01008)=3u<<8;DTREG(0x01c01040)=3u<<8;
 backlight(YELLOW);
 unsigned keep[6];for(unsigned i=0;i<6;i++)keep[i]=T0(0x10+4*i);   // TIM12 TIM34 PRD12 PRD34 TCR TGCR as KORG left them
 T0(0x20)=0;T0(0x24)=0;T0(0x10)=0;T0(0x18)=0xffffffffu;T0(0x24)=5;T0(0x20)=0x80;
 if(lcd_ok){
  splash();
  for(unsigned budget=20000000;budget && T0(0x10)<TICKS_S;budget--){}
 }
 T0(0x20)=0;T0(0x10)=0;
 PANEL(0x30)=0;PANEL(0x04)=0;PANEL(0x34)=1;PANEL(0x20)=100;PANEL(0x24)=0;PANEL(0x0c)=3;PANEL(0x08)=7;PANEL(0x30)=0x6001;
 for(unsigned i=0;i<4096&&(PANEL(20)&1);i++)(void)PANEL(0);
 for(unsigned i=0;i<5;i++){for(unsigned w=0;w<100000&&!(PANEL(20)&32);w++){}PANEL(0)=i?0:0x80;}
 T0(0x20)=0x80;
 key_n=0;key_gap=0;
 unsigned sel=0,start=0,last_key=0u-TICKS_S,shown=9,polls=0,moved=0,go=0,redraw=0;
 for(;;){
  unsigned t=T0(0x10);
  if(t)moved=1;
  unsigned d=t-start,el=d>=4*TICKS_S?4:d>=3*TICKS_S?3:d>=2*TICKS_S?2:d>=TICKS_S;
  if(el>=4)break;
  if(++polls>80000000u||(!moved&&polls>2000000u))break;
  if(4-el!=shown||redraw){shown=4-el;redraw=0;menu_draw(sel,shown);}
  unsigned k=key_poll();
  if(k&&t-last_key>TICKS_S/4){
   last_key=t;
   if(k<9){sel=k-1;go=1;break;}
   if(k==24){go=1;break;}
   sel=k>=16?k-16:(sel+(k==10?7:1))&7;start=t;polls=0;redraw=1;
  }
  else if(k>=16){sel=k-16;start=t;polls=0;redraw=1;}
  else if(k)redraw=1;
 }
 (void)go;
 // Give TMR0 back as it was, counters at 0: the app's 1 ms systick keeps the
 // timer running and only sets the period, so a counter left past the period
 // would delay its first tick until the 32-bit wrap (minutes).
 T0(0x20)=0;T0(0x24)=0;T0(0x10)=0;T0(0x14)=0;T0(0x18)=keep[2];T0(0x1c)=keep[3];T0(0x24)=keep[5];T0(0x20)=keep[4];
 report("READ SD",sel+1,CYAN);
 return sel;
}
