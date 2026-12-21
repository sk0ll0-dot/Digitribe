// SPDX-License-Identifier: AGPL-3.0-or-later
// ABI for the supplied 93a1 Pulse10 image only.
#include <stdint.h>
#include "hw_mmcsd.h"
#define WORD(a) (*(volatile unsigned *)(a))
#define SDREG(x) WORD(0x01c40000u+MMCSD_##x)
#define rca WORD(0x8000ff38u)
#define reason WORD(0x8000ff40u)
#define detail WORD(0x8000ff3cu)
#define sectors WORD(0x80004b34u)
extern int sd_cmd(unsigned,unsigned,uint32_t *,unsigned char *);
#define PART __attribute__((section(".identify"),noinline))
#define ENTRY __attribute__((section(".initialize"),noinline))
#include "sdsc.h"
__attribute__((section(".transfer"),noinline))
int transfer(unsigned cmd,unsigned sector,uint32_t *reply,unsigned char *data){
 if(sector>=sectors || sector>=4194304u || (cmd==0x2a18 && !sector))return 0;
 return sd_cmd(cmd,sector<<9,reply,data);
}
