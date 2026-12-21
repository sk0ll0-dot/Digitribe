// SPDX-License-Identifier: AGPL-3.0-or-later
// One-shot FAT32 diagnostic journal. Only existing signed blank sectors.
#define PASSAGE ((volatile unsigned *)0x8001ffc0)
#define KEY 0x44543132u
static __attribute__((target("thumb"),noinline)) unsigned logcrc(const unsigned char *p,unsigned n){
 unsigned v=~0u;
 while(n--){v^=*p++;for(int i=0;i<8;i++)v=(v>>1)^((v&1)?0xedb88320u:0);}
 return ~v;
}
static void hex8(unsigned char *p,unsigned v){
 for(int i=7;i>=0;i--){p[i]="0123456789ABCDEF"[v&15];v>>=4;}
}
static unsigned blank(unsigned char *p,unsigned slot){
 for(unsigned j=0;j<512;j++){
  unsigned c=j<12?"DGT23 EMPTY "[j]:j==12?'0'+slot:j==13?'\r':j==14?'\n':' ';
  if(p[j]!=c)return 0;
 }
 return 1;
}
static __attribute__((target("thumb"),noinline)) int last_cluster(unsigned fat,unsigned size,unsigned copies,unsigned cluster,unsigned char *p){
 for(unsigned i=0;i<copies;i++)
  if(!block_read(fat+i*size+cluster/128,p)||(le(p+4*(cluster%128))&0xfffffff)<0xffffff8)return 0;
 return 1;
}
static unsigned locate(unsigned fat,unsigned size,unsigned copies,unsigned data,unsigned sp,
                       unsigned count,unsigned dir,unsigned marker,unsigned char *p){
 if(sp<4||dir-2>=count||dir==marker||!last_cluster(fat,size,copies,dir,p))return 0;
 unsigned file=0;
 for(unsigned j=0;j<sp;j++){
  if(!block_read(data+(dir-2)*sp+j,p))return 0;
  for(unsigned k=0;k<512;k+=32){
   unsigned char *e=p+k;
   if(!*e)goto done;
   unsigned i=0;while(i<11&&e[i]=="BOOT    TXT"[i])i++;
   if(i!=11)continue;
   if(file||(e[11]&~0x20)||le(e+28)!=2048)return 0;
   file=((unsigned)h(e+20)<<16)|h(e+26);
   if(file-2>=count||file==dir||file==marker)return 0;
  }
 }
done:
 if(!file||!last_cluster(fat,size,copies,file,p))return 0;
 return data+(file-2)*sp;
}
static int save_log(unsigned lba,unsigned slot,const char *event,unsigned value){
 if(!lba||slot>=4)return 0;
 unsigned char a[512],v[512];
 if(!block_read(lba+slot,a)||!blank(a,slot))return 0;
 for(unsigned i=0;i<512;i++)a[i]=' ';
 const char *prefix="DGT35 STEP ";
 unsigned i=0;
 while(*prefix)a[i++]=*prefix++;
 a[i++]='0'+slot;a[i++]=' ';
 while(*event&&i<80)a[i++]=*event++;
 a[i++]=' ';hex8(a+i,value);i+=8;a[i++]='\r';a[i++]='\n';
#ifdef LOADER
 const char *names[]={"STOCK_EXPECTED","APP_EXPECTED","APP_BYTES","LOG_LBA","CPU_MODE","MMU_CACHE","SD_RCA","BOOT_OBSERVED"};
 unsigned flags,control;
 __asm__ volatile("mrs %0,cpsr":"=r"(flags));
 __asm__ volatile("mrc p15,0,%0,c1,c0,0":"=r"(control));
 unsigned fields[]={0,image_crc,image_size,lba,flags&31,control&0x1005,rca,value};
 for(unsigned k=0;k<8;k++){
  const char *q=names[k];while(*q)a[i++]=*q++;
  a[i++]='=';hex8(a+i,fields[k]);i+=8;a[i++]='\r';a[i++]='\n';
 }
#endif
 hex8(a+502,logcrc(a,502));a[510]='\r';a[511]='\n';
 if(!block_write(lba+slot,a)||!block_read(lba+slot,v))return 0;
 for(i=0;i<512;i++)if(a[i]!=v[i])return 0;
 return 1;
}
