#include "splash.h"
// D4 standard-capacity build. See ../BUILD.md.
// SPDX-License-Identifier: AGPL-3.0-or-later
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
  text(2,1,"SDSC INIT FAILED",0);
  text(4,1,"1 GB FAT32 ONLY",0);
 }else if(rgb==1 && (fault[0]||fault[1])){
  text(0,1,"DIGIBOOT STOP",0);text(0,85,digits,0);
  text(1,1,"SD CONTROLLER",0);
  fault_rows(0);fault_rows(1);
 }else{text(1,1,"DIGIBOOT",0);text(3,1,code>=76&&code<=78?"STOP CHECK FAT32":msg,0);text(5,1,digits,0);}
 lcd_push();
}

// Keep D4 automatic. Only Digitribe has the SDSC storage driver.
// Use bounded delays here so D4 never has to touch the panel UART or timer.
static THUMB void launch_screen(void){
 if(!lcd_ok)return;
 backlight(YELLOW);
 splash();
 settle(40000000);
 cls();
 text(0,40,"DIGIBOOT",0);
 for(unsigned i=0;i<128;i++)frame[i]^=127;
 text(2,22,"DIGITRIBE 93A1",0);
 text(4,31,"1 GB  SDSC",0);
 text(6,31,"AUTO START",0);
 lcd_push();
 settle(30000000);
}
