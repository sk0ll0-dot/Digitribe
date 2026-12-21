// SPDX-License-Identifier: AGPL-3.0-or-later
#include "knot.h"
static THUMB void splash(void){
 if(!lcd_ok)return;
 cls();
 const unsigned char *p=knot;
 for(unsigned row=0;row<8;row++){
  unsigned x=*p++,n=*p++;
  copy4(frame+128*row+x,p,n);
  p+=n;
 }
 lcd_push();
}
