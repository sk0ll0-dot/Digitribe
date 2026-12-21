// D3 changes for 93a1. See README.txt.
// D2 changes for SD controller timing and fault details. See README.txt.
// Experimental MMCSD0 PIO, SDHC, 1-bit bus. No power or pin remapping.
// Reject unconfigured pins. Writes require explicit bench build.
#include "hw_mmcsd.h"
#include "soc_AM1808.h"
#define DTREG(a) (*(volatile uint32_t *)(a))
#define SDREG(x) DTREG(SOC_MMCSD_0_REGS+MMCSD_##x)
#ifndef DT_CARD_WRITE
#define DT_CARD_WRITE 0
#endif
static unsigned reason,detail,sector_id,progress;
#define FAIL(n) do{reason=(n);return 0;}while(0)
static uint32_t rca,budget;
// D2: after identification try CLKRT 31 (module clock/64).
// sd_fast=0 keeps the old slow clock (fallback after a failed read).
static unsigned sd_fast=1;
static unsigned fault[2],address[2];
// Conservative fixed waits. These run with the CPU caches off.
static __attribute__((target("thumb"),noinline)) void settle(unsigned n){
 while(n--)__asm__ volatile("nop");
}
static __attribute__((target("thumb"),noinline)) int sd_cmd(unsigned cmd,uint32_t arg,uint32_t *response,uint8_t *buf){
 if((cmd&63)==17){sector_id=arg;progress=0;}
 if(!budget)FAIL(68);
 unsigned pos=0,wr=(cmd&63)==24,seen=0;
 (void)SDREG(MMCST0);
 if(buf){
   SDREG(MMCBLEN)=512;SDREG(MMCNBLK)=1;
   SDREG(MMCFIFOCTL)=wr?7:1;SDREG(MMCFIFOCTL)=wr?6:0;
   if(wr)for(;pos<32;pos+=4){uint32_t w;memcpy(&w,buf+pos,4);SDREG(MMCDXR)=w;}
 }
 SDREG(MMCARGHL)=arg;SDREG(MMCCMD)=cmd|0x80;
 for(unsigned timeout=0;timeout<2000000;timeout++){
   if(!budget)FAIL(68);
   --budget;
   unsigned st=SDREG(MMCST0);seen|=st;detail=((cmd&63)<<24)|seen;
   if(st&0xf8){
     fault[!sd_fast]=detail;
     address[!sd_fast]=arg;
     FAIL(69);
   }
   // After first data-ready, check live FIFO empty before each word.
   // A threshold interrupt need not recur while data remains queued.
   if(buf && !wr && pos<512 && (seen&MMCSD_MMCST0_DRRDY)){
     while(pos<512 && !(SDREG(MMCST1)&MMCSD_MMCST1_FIFOEMP)){
       uint32_t v=SDREG(MMCDRR);
       memcpy(buf+pos,&v,4);
       pos+=4;
     }
   }
   if(buf && wr && pos<512 && (st&512)){
     for(unsigned k=0;k<8;k++,pos+=4){
       uint32_t v;
       if(wr){memcpy(&v,buf+pos,4);SDREG(MMCDXR)=v;}
       else {v=SDREG(MMCDRR);memcpy(buf+pos,&v,4);}
     }
   }
   if((seen&4)&&(!buf||((seen&1)&&pos==512))&&(!(cmd&256)||(seen&2))){
     detail=*response=SDREG(MMCRSP67);return 1;
   }
 }
 progress=(pos<<16)|(SDREG(MMCST1)&65535);FAIL(70);
}
static int card_init(void){
 budget=16000000;
 // PSC0 module 5 (MMCSD0). Avoid controller access during transitions or clock gating.
 detail=DTREG(SOC_PSC_0_REGS+0x128); if(detail&1u)FAIL(65);
 detail=DTREG(SOC_PSC_0_REGS+0x814); if((detail&0x103fu)!=0x1003u)FAIL(66);
 uint32_t r;
 detail=DTREG(SOC_SYSCFG_0_REGS+0x148); if((detail&0xfff)!=0x222)FAIL(67);
 // 55: started by the boot hook, Hacktribe's own SD driver has just used the card.
 // Stop EDMA3 CC0 events 16/17 (MMCSD0 RX/TX) so no DMA channel drains the FIFO
 // behind this PIO driver, and empty the FIFO. Only if the EDMA module is on.
 if((DTREG(SOC_PSC_0_REGS+0x800)&0x3fu)==3u){
   DTREG(0x01c01028)=3u<<16;   // EECR: event enable clear
   DTREG(0x01c01008)=3u<<16;   // ECR: pending event clear
   DTREG(0x01c01040)=3u<<16;   // SECR: secondary event clear
 }
 settle(sd_fast?200000:1000000);
 SDREG(MMCFIFOCTL)=1;SDREG(MMCFIFOCTL)=0;(void)SDREG(MMCST0);
 SDREG(MMCCTL)=3;SDREG(MMCIM)=0;SDREG(MMCCLK)=255;settle(8192);
 SDREG(MMCTOR)=8191;SDREG(MMCTOD)=65535;SDREG(MMCCTL)=0;settle(8192);SDREG(MMCCLK)=511;settle(100000);
 reason=71;
 if(!sd_cmd(0x4000,0,&r,0))return 0;
 settle(100000);
 {
  // Separate idle command after the controller's initialization clocks.
  if(!sd_cmd(0,0,&r,0))return 0;
  settle(100000);
 }
 // Do not infer the card type from a missed CMD8. Restart the
 // whole negotiation on failure. Only request high-capacity mode.
 if(!sd_cmd(0x208,0x1aa,&r,0)||(r&4095)!=0x1aa)return 0;
 reason=72;for(unsigned k=0;k<1024;k++){
   if(!sd_cmd(0x237,0,&r,0)||!(r&32)||!sd_cmd(0x629,0x40ff8000u,&r,0))return 0;
   if(r&0x80000000u)break;
   settle(16000);
 }
 if(!(r&0x80000000u))FAIL(72);
 if(!(r&0x40000000u)){address[!sd_fast]=r;FAIL(89);}

 reason=73;if(!sd_cmd(0x402,0,&r,0)||!sd_cmd(0x203,0,&r,0))return 0;
 reason=74;rca=r&0xffff0000u;
 int ok=rca&&sd_cmd(0x307,rca,&r,0)&&!(r&0xfdffe008u);if(ok)reason=0;
 if(ok&&sd_fast){SDREG(MMCCLK)=255;settle(8192);SDREG(MMCCLK)=31;settle(8192);SDREG(MMCCLK)=0x11f;settle(8192);}
 return ok;
}
static int block_read(uint32_t l,uint8_t *p){
 uint32_t r;
 return sd_cmd(0x2211,l,&r,p)&&!(r&0xfdffe008u);
}
static int block_write(uint32_t l,uint8_t *p){
 uint32_t r;
 if(!sd_cmd(0x2a18,l,&r,p)||(r&0xfdffe008u))return 0;
 for(unsigned i=0;i<1024;i++){
   if(!sd_cmd(0x20d,rca,&r,0)||(r&0xfdffe008u))return 0;
   if((r&0x1f00)==0x900)return 1;
 }
 return 0;
}
