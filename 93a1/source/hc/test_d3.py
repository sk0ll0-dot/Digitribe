# D3 retry and capacity tests
# D2 SDHC and SDSC tests.
# SPDX-License-Identifier: AGPL-3.0-or-later
# D1 checks adapted from BootMenu rev6 test_rev2.py for the supplied 93a1 files.
# Boot Menu 01 rev2 panel/LCD/backlight test. Real beat.bin in Unicorn, modelled
# SD card (model.py), LCD on SPI0, TMR0 at 24 MHz, panel MCU on UART0, EDMA.
# Simulation evidence only.
from unicorn import *
from unicorn.arm_const import *
from model import model
import struct, sys
from pathlib import Path
b=open('beat.bin','rb').read()
S=24000000
shots=Path(sys.argv[1] if len(sys.argv)>1 else 'shots');shots.mkdir(exist_ok=True)
P=lambda pad:[4,pad-1,0,90,1]          # TRIGGER form
K=lambda pad:[2,0x10+pad,0,90,1]       # continuous KNOB form (Freetribe: pads id >= 0x11)
ENC=[1,2,0,1,0];BTN=[0,5,1,0,0];REL=[0,5,0,0,0]
KN=lambda v:[2,3,0,v,0]   # knob (id < 0x11), value 0-255
# name: (events [(s,bytes)], file slot on card, expected app digit, dma on, backlight pins output, shot)
def run(name,events,digit,want,dma,blout,silent=0):
 case='log-key1'
 u=Uc(UC_ARCH_ARM,UC_MODE_ARM);u.ctl_set_cpu_model(UC_CPU_ARM_926)
 for a,n in [(0x80000000,131072),(0xc0200000,0x50000),(0x1c00000,0x400000)]:u.mem_map(a,n)
 u.mem_write(0x80000000,b);u.mem_write(0x1d0c014,b"`")
 st=model(u,case)
 st['inject']=name
 disk=st['disk']
 root=disk[16032]
 apps=[]
 for i,letter in enumerate("T234"):
  raw=Path('Card-data/DG'+letter+'APP.BIN').read_bytes()
  apps.append(raw)
  first=6+i*64
  e=64+i*32
  root[e:e+11]=('DG'+letter+'APP  BIN').encode()
  struct.pack_into('<HI',root,e+26,first,len(raw))
  for cl in range(first,first+64):
   for f in (32,8032):
    sec=disk.setdefault(f+cl//128,bytearray(512))
    struct.pack_into('<I',sec,4*(cl%128),cl+1 if cl<first+63 else 0xfffffff)
   for j in range(8):
    k=((cl-first)*8+j)*512
    disk[16032+(cl-2)*8+j]=bytearray(raw[k:k+512])
 if name=="no log":root[32]=229
 if name=="short log":disk[16048][29]=7
 if name=="used log":disk[16057][0]=42
 if name=="safe":root[192:203]=b"DGTSAFE TXT"
 if name=="crc":disk[16065][50]^=2
 if name=="marker":disk[16040]=bytes(512)
 if name=="missing":root[64]=229
 if name=="fat":disk[0][510]=0
 if name=="bad chain":disk[8032][24]=0
 logsector=16056
 if name in ('64GB-FAT32','64GB-type07'):
  # Sparse model of a single MBR partition, 32 KiB clusters.
  base=2048;total=124997952;sz=16000
  boot=bytearray(disk[0]);boot[13]=64
  struct.pack_into('<II',boot,32,total,sz)
  mbr=bytearray(512);mbr[510:]=bytes.fromhex('55aa')
  mbr[450]=12 if name=='64GB-FAT32' else 7
  struct.pack_into('<II',mbr,454,base,total)
  data=base+32+2*sz
  layout={0:mbr,base:boot,data:root,data+64:disk[16040],data+128:disk[16048]}
  logsector=data+192
  for j in range(4):layout[logsector+j]=disk[16056+j]
  f=bytearray(512)
  for cl in range(2,6):struct.pack_into('<I',f,cl*4,0xfffffff)
  for i,raw in enumerate(apps):
   cl=6+8*i
   struct.pack_into('<H',root,90+i*32,cl)
   for j in range(8):
    struct.pack_into('<I',f,4*(cl+j),cl+j+1 if j<7 else 0xfffffff)
   for j in range(512):
    layout[data+(cl-2)*64+j]=raw[j*512:j*512+512]
  layout[base+32]=layout[base+32+sz]=f
  disk.clear();disk.update(layout)
 if name=='16GB':
  from volume import fixture
  real,logsector=fixture()
  disk.clear();disk.update(real)
 put=lambda a,v:u.mem_write(a,struct.pack('<I',v))
 put(0x01c10810,0 if name=="no lcd" else 0x1003);put(0x01c41004,0x1000003);put(0x01c41050,8);put(0x01c4104c,1);put(0x01c41010,0x200)
 put(0x01e26088,0 if blout else 0x38)
 put(0x01c20018,0x5dbf);put(0x01c2001c,0x1234);put(0x01c20020,0x80);put(0x01c20024,0x7)   # TMR0 as a 1 ms systick
 if dma:put(0x01c01020,0x300)
 lcd={'page':0,'data':0,'col':0,'fb':bytearray(1024),'frames':[],'n':0};bl=[];edma=[];rx=[]
 def w(u,acc,a,s,v,d):
  if a==0x01e260b8:lcd['data']=1
  elif a==0x01e260bc:lcd['data']=0;lcd['n']=0
  elif a==0x01c4103c:
   x=v&255
   if lcd['data']:
    lcd['fb'][lcd['page']*128+lcd['col']]=x;lcd['col']+=1
    if lcd['page']==7 and lcd['col']==128:lcd['frames'].append(bytes(lcd['fb']))
   else:
    lcd['n']+=1
    if lcd['n']==1:lcd['page']=x&7;lcd['col']=0
  elif a in(0x01e26090,0x01e26094):bl.append((a,v))
  elif a in(0x01c01028,0x01c01008,0x01c01040):edma.append((a,v))
 for a in(0x01c4103c,0x01e260b8,0x01e260bc,0x01e26090,0x01e26094,0x01c01008,0x01c01028,0x01c01040):u.hook_add(UC_HOOK_MEM_WRITE,w,begin=a,end=a)
 clk={'t':0,'on':0}
 def tw(u,acc,a,s,v,d):
  if a==0x1c20020 and v==0x80:clk['on']=1;clk['t']=0
  if a==0x1c20020 and v==0:clk['on']=0
 u.hook_add(UC_HOOK_MEM_WRITE,tw,begin=0x1c20020,end=0x1c20020)
 def tr(u,acc,a,s,v,d):
  if clk['on']:clk['t']+=6000
  put(0x1c20010,clk['t']&0xffffffff)
 u.hook_add(UC_HOOK_MEM_READ,tr,begin=0x1c20010,end=0x1c20010)
 q=[0x55]*7;sched=sorted((int(t*S),m) for t,m in events)   # stale bytes before the menu
 tx=[]
 def txw(u,acc,a,s,v,d):tx.append(v&255)
 u.hook_add(UC_HOOK_MEM_WRITE,txw,begin=0x1c42000,end=0x1c42000)
 cfg={}
 def cw(u,acc,a,s,v,d):cfg[a-0x1c42000]=v
 u.hook_add(UC_HOOK_MEM_WRITE,cw,begin=0x1c42004,end=0x1c42037)
 def pr(u,acc,a,s,v,d):
  if silent and 0x80 not in tx:q.clear();return put(a,0x60) if a==0x1c42014 else None
  while sched and clk['on'] and clk['t']>=sched[0][0]:q.extend(sched.pop(0)[1])
  # with UART DMA on, the DMA takes every byte unless the event is disabled
  if dma and not any(x==0x01c01028 and y&0x100 for x,y in edma):q.clear()
  if a==0x1c42014:put(a,0x60|(1 if q else 0))
  if a==0x1c42000:put(a,q.pop(0) if q else 0)
 u.hook_add(UC_HOOK_MEM_READ,pr,begin=0x1c42000,end=0x1c42017)
 out=[]
 def watch(u,a,p,s,v,d):
  out.append(v)
  if len(out)%13==0 and v==247 and out[-8] not in (0,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126):u.emu_stop()
 u.hook_add(UC_HOOK_MEM_WRITE,watch,begin=0x1d0c000,end=0x1d0c000)
 u.emu_start(0x80000000,0x80000004,timeout=1000000)
 u.emu_start(0x80000004,0x80000000,timeout=12000000,count=115000000)
 codes=[out[j+5] for j in range(0,len(out),13)];vals=[out[j+6] for j in range(0,len(out),13)]

 from check_lcd import verify
 if name=="no lcd":assert not lcd["frames"]
 else:verify(lcd["frames"])
 assert len(out)%13==0
 for i in range(0,len(out),13):
  assert out[i:i+5]==[240,125,68,71,44] and sum(out[i+1:i+12])%128==0 and out[i+12]==247
 assert struct.unpack('<6I',u.mem_read(0x1c20010,24))==(0,0,0x5dbf,0x1234,0x80,7)
 assert not st['writes']
 if name in ('legacy','sdsc','badcrc','cmd55'):
  assert 17 not in st['cmd'] and 24 not in st['cmd']
  if name in ('badcrc','legacy'):assert 41 not in st['cmd']
  if name=='sdsc':assert st['cmd'].count(41)==2
 if name in ('miss8','hc-retry'):
  assert 109 in codes and st['cmd'].count(8)==2 and st['cmd'].count(41)==(1 if name=='miss8' else 2)
 if name=='retry':
  assert 109 in codes and st['clk'][-1]==511
 if name in ('legacy','sdsc'):print(st['cmd'],end=' ')
 print(name,'frames',len(lcd['frames']),'end code',codes[-1],end=' ')
 if name!='old':
  assert 114 in codes and vals[codes.index(114)]+1==digit
 else:
  assert 114 not in codes and len(lcd['frames'])==1 and not bl
 if want>8:
  assert codes[-1]==want and bl[-2][1]==8 and bl[-1][1]==48
  if want==89:
   assert not any(lcd['frames'][-1][3*128:4*128])
   assert any(lcd['frames'][-1][4*128:5*128])
   assert any(lcd['frames'][-1][6*128:7*128])
  print('STOP',want)
  return lcd['frames']
 assert codes[-1]==122 and u.reg_read(UC_ARM_REG_PC)==0x80000000
 app=apps[want-1]
 n,crc=struct.unpack_from('<II',app,8)
 assert u.mem_read(0x80000000,n)==app[512:512+n]
 assert sum(v<<(7*i) for i,v in enumerate(out[-7:-2]))==crc
 if name!='old' and blout:assert bl[-1]==(0x01e26090,56)
 if name!='old' and not blout:assert not bl
 armed=name not in ('no log','short log','used log')
 p=struct.unpack('<III',u.mem_read(0x8001ffc0,12))
 assert (p==(0x44543132,logsector,0xffffffff-logsector) if armed else p[0]==0)
 print('app',want,'CRC %08X'%crc,'armed',armed)
 if name=='pad 1' or name=='old':
  # Invoke the 93a1 application checkpoint in isolation, not full board startup.
  u.mem_map(0xffff0000,0x10000)
  u.reg_write(UC_ARM_REG_SP,0xffff1f00)
  for slot in [1,2,3]:
   u.reg_write(UC_ARM_REG_R0,slot)
   u.reg_write(UC_ARM_REG_LR,0xc0208000)
   u.emu_start(0x8001dd95,0xc0208000,timeout=2000000,count=10000000)
   assert u.reg_read(UC_ARM_REG_PC)==0xc0208000
   data=disk[16056+slot]
   print('  simulated app write',st['writes'],data[:54])
   assert data.startswith(b'DGT35 STEP '+str(slot).encode())
  assert st['writes']==[16057,16058,16059] and disk[16056].startswith(b'DGT23 EMPTY')
  (shots/'simulated.bin').write_bytes(b''.join(disk[k] for k in range(16056,16060)))
 return lcd['frames']
def png(fb,path):
 from PIL import Image
 s=4;im=Image.new('RGB',(128*s+16,64*s+16),(10,10,0));px=im.load()
 for y in range(64):
  for x in range(128):
   c=(255,230,0) if fb[(y>>3)*128+x]>>(y&7)&1 else (40,36,0)
   for dy in range(s-1):
    for dx in range(s-1):px[8+x*s+dx,8+y*s+dy]=c
 im.save(path)

import zlib
assert b[-8:-4]==b'DGB1' and zlib.crc32(b[:-4])==int.from_bytes(b[-4:],'little')
for i in range(1,5):
 frames=run('pad '+str(i),[(0.6,P(i))],i,i,1,1)
 if i==1:
  for j,frame in enumerate(frames):
   png(frame,shots/('lcd%d.png'%j))
   (shots/('lcd%d.bin'%j)).write_bytes(frame)
run("no lcd",[],1,1,1,1)
assert len(run("timeout",[],1,1,0,1))>=6
run('dial/play',[(0.5,ENC),(1,[0,2,1,0,0])],2,2,1,1)
run('empty pad',[(0.6,P(5))],5,85,0,1)
run('knob/play',[(0.5,KN(70)),(0.9,[0,2,1,0,0])],3,3,0,1,1)
run('no backlight',[(0.5,K(4))],4,4,0,0)
for name,want in [('no log',1),('short log',1),('used log',1),('safe',80),('crc',88),('marker',83),('missing',85),('fat',75),('bad chain',86)]:
 frames=run(name,[(0.6,P(1))],1,want,0,1)
 if name=='crc':png(frames[-1],shots/'stop.png')

for name,want in [('64GB-FAT32',1),('64GB-type07',76),('legacy',69),('miss8',1),('hc-retry',1),('sdsc',89),('badcrc',69),('cmd55',69),('readcrc',69),('retry',1)]:
 frames=run(name,[(0.6,P(1))],1,want,0,1)
 png(frames[-1],shots/(name+'.png'))
if Path("test/volume.img").is_file():
 for i in range(1,5):run('16GB',[(0.6,P(i))],i,i,1,1)
print('All D3 tests passed.')
