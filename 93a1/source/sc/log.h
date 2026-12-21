// D4 standard-capacity build. See ../BUILD.md.
// SPDX-License-Identifier: AGPL-3.0-or-later
static unsigned logcrc(const unsigned char *p,unsigned n){
 unsigned v=~0u;
 while(n--){v^=*p++;for(int i=0;i<8;i++)v=(v>>1)^((v&1)?0xedb88320u:0);}
 return ~v;
}
static __attribute__((target("thumb"),noinline)) int last_cluster(unsigned fat,unsigned size,unsigned copies,unsigned cluster,unsigned char *p){
 for(unsigned i=0;i<copies;i++)
  if(!block_read(fat+i*size+cluster/128,p)||(le(p+4*(cluster%128))&0xfffffff)<0xffffff8)return 0;
 return 1;
}
