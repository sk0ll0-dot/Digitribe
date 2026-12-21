# SPDX-License-Identifier: AGPL-3.0-or-later
# Exercise the packaged ARM loader and 93a1 routines on a FAT32 image in RAM.
from unicorn import *
from unicorn.arm_const import *
from pathlib import Path
import zlib,struct,subprocess
root=Path('Card-data')
disk=Path('test/base.img')
assert disk.is_file() and disk.stat().st_size==960*1024**2
blocks=disk.stat().st_size//512
boot=(root/'KORG/hacktribe/DGTBOOT.BIN').read_bytes()
raw=(root/'DGTAPP.BIN').read_bytes()
ext=(root/'DGTEXT.BIN').read_bytes()
length,crc=struct.unpack_from('<II',raw,8)
app=raw[512:512+length]
assert zlib.crc32(app)==crc and length<=130560
assert zlib.crc32(app[:0x14000]+bytes(4)+app[0x14004:])==int.from_bytes(app[0x14000:0x14004],'little')
assert boot[8184:8188]==b'DGB1' and zlib.crc32(boot[:-4])==int.from_bytes(boot[-4:],'little')
def get(sector):
 with disk.open('rb') as f:f.seek(512*sector);return f.read(512)
b=get(0)
fat=int.from_bytes(b[14:16],'little');sz=int.from_bytes(b[36:40],'little')
spc=b[13];data=fat+sz*b[16]
def first(name):
 d=get(data);j=next(j for j in range(0,512,32) if d[j:j+11]==name)
 return data+(int.from_bytes(d[j+26:j+28],'little')-2)*spc
def emulate(mode,loader):
 offset=2048 if mode=='mbr' else 0
 def media(block):
  if not offset:return get(block)
  if block==0:
   part=bytearray(512);part[450]=12;part[510:]=bytes.fromhex('55AA')
   struct.pack_into('<II',part,454,offset,blocks);return part
  assert block>=offset
  return get(block-offset)

 u=Uc(UC_ARCH_ARM,UC_MODE_ARM);u.ctl_set_cpu_model(UC_CPU_ARM_926)
 for a,n in [(0x80000000,131072),(0xc0200000,0x50000),(0xc1000000,0x500000),(0xffff0000,65536),(0x1c00000,0x400000)]:u.mem_map(a,n)
 def put(a,v):u.mem_write(a,struct.pack('<I',v))
 def val(a):return int.from_bytes(u.mem_read(a,4),'little')
 for a,v in [(0x01c10800,3),(0x01c10814,0x1003),(0x01c14148,0x222),(0x01d0c014,96)]:put(a,v)
 q=[];writes={};tx=bytearray();cmds=[];arg=0;selected=False;current=None;out=[]
 def write(m,t,a,s,v,x):
  nonlocal arg,selected,current
  if a==0x1c4002c:
   tx.extend(struct.pack('<I',v))
   if len(tx)==512:
    assert current in allowed and not loader
    writes[current]=bytes(tx);tx.clear();put(0x1c40008,5)
   return
  if a==0x1c40034:arg=v;return
  if a!=0x1c40030:return
  c=v&63;cmds.append(c)
  assert c in (0,8,55,41,2,3,7,9,16,17,13,24),c
  if c==0:selected=False
  if c==41:assert arg==(0x00ff8000 if mode=='old' else 0x40ff8000)
  r={8:426,55:32,41:0xc0ff8000 if mode=='HC' else 0x80ff8000,3:65536,13:0x900}.get(c,0)
  st=7
  if c==8 and mode in ('old','bad8'):st=16 if mode=='old' else 128
  if c==9:
   assert arg==65536
   # CSD v1 geometry for 960 MiB, 3840 * 512 logical sectors.
   size=3839+offset//512
   r=0x40000000 if mode=='badcsd' else 0x00260032
   put(0x1c40040,(9<<16)|(size>>2))
   put(0x1c4003c,((size&3)<<30)|(7<<15))
  if c==16:
   assert arg==512 and 9 in cmds and 7 in cmds
   if mode=='reject16':r=1<<29
   else:selected=True
  if c in (17,24):
   assert selected and arg%512==0 and 0<=arg<(blocks+offset)*512,(mode,c,arg)
   current=arg//512
   if c==17:
    payload=writes.get(current,media(current))
    if mode=='mismatch':
     begin=first(b'DGTAPP  BIN')
     if begin<=current<begin+512:
      k=(current-begin)*512
      payload=original[k:k+512]
    if mode=='badfat' and not current:payload=bytes(512)
    q[:]=struct.unpack('<128I',payload);st=1029
   else:
    assert current in allowed and len(tx)==32
    st=517
  put(0x1c40044,r);put(0x1c40008,st)
 def read(m,t,a,s,v,x):put(a,q.pop(0))
 def watch(u,a,p,s,v,d):
  out.append(v)
  if len(out)%13==0 and out[-8] not in [0,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126]:u.emu_stop()
 u.hook_add(UC_HOOK_MEM_WRITE,write,begin=0x1c4002c,end=0x1c40037)
 u.hook_add(UC_HOOK_MEM_READ,read,begin=0x1c40028,end=0x1c4002b)
 u.hook_add(UC_HOOK_MEM_WRITE,watch,begin=0x1d0c000,end=0x1d0c000)
 allowed=set()
 ok=mode in ('old','new','mbr')
 if loader:
  put(0x01c10810,0x1003);put(0x01c41004,0x1000003);put(0x01c41050,8);put(0x01c4104c,1);put(0x01c41010,0x200)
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
  u.mem_write(0x80000000,boot)
  u.emu_start(0x80000000,0x80000004,count=2)
  u.emu_start(0x80000004,0x80000000,count=490000000,timeout=21000000)
  from check_lcd import verify
  verify(lcd['frames'])
  if mode=='old':
   for j,fb in enumerate(lcd['frames']):Path('test/lcd%d.bin'%j).write_bytes(fb)
  print('loader' ,mode,'code',out[-8],'read count',cmds.count(17))
  assert not writes
  if ok:
   assert out[-8]==122 and u.reg_read(UC_ARM_REG_PC)==0x80000000
   assert bytes(u.mem_read(0x80000000,len(app)))==app and val(0x8001ffc0)==0
  else:
   if mode=='mismatch':assert out[-8]==91
   else:assert out[-8]!=122 and (mode=='badfat' or 17 not in cmds)
  return
 u.mem_write(0x80000000,app)
 for lo,hi in [(0xcb68,0x14000),(0x17ba0,0x17ba8)]:u.mem_write(0x80000000+lo,bytes(hi-lo))
 def call(pc,a=0,b=0,end=0x80000000):
  u.reg_write(UC_ARM_REG_SP,0xffff1f00);u.reg_write(UC_ARM_REG_LR,0x80000000)
  u.reg_write(UC_ARM_REG_R0,a);u.reg_write(UC_ARM_REG_R1,b)
  u.emu_start(0x80000001+pc,end,count=65000000,timeout=9000000)
  assert u.reg_read(UC_ARM_REG_PC)==end,hex(u.reg_read(UC_ARM_REG_PC))
  return u.reg_read(UC_ARM_REG_R0)
 print('app',mode,end=' ')
 assert call(0x4968)==int(ok),(cmds,hex(val(0x8000ff3c)),val(0x8000ff40))
 if not ok:
  assert not call(0x4b54,1,0xc1140000) and 17 not in cmds and not writes
  print('refused');return
 assert val(0x80004b34)==blocks+offset
 assert call(0x8dc8,0xc1140000)==1
 assert u.mem_read(0xc1140000,57856)==ext[512:512+57856]
 print('DSP matched',end=' ')
 assert call(0x7828)==0
 print('saves mapped',end=' ')
 put(val(0x8001bf78),1)
 msg=call(0x1bdb8,end=0x8001bdde)
 assert bytes(u.mem_read(msg,11))==b'Loading PCM'
 print('PCM ready',end=' ')
 assert not call(0x4b54,blocks+offset,0xc1120000)
 assert not call(0x89b0,0,0xc1120000)
 assert not writes
 lba=offset+first(b'DT128S  DGT')+1
 allowed.add(lba)
 sample=bytes((i*3+7)%256 for i in range(512));u.mem_write(0xc1120000,sample)
 assert call(0x89b0,lba,0xc1120000)==1
 assert writes=={lba:sample}
 assert call(0x4b54,lba,0xc1121000)==1 and bytes(u.mem_read(0xc1121000,512))==sample
 print('save sector',lba,'verified')
 # The 93a1 A/B session write loop, with a known six-sector payload.
 slot=offset+first(b'DTRIBE_ADGT')
 assert val(0xc10f5e28)==slot
 allowed.update(range(slot+1,slot+7))
 payload=b''.join(bytes([n])*512 for n in range(1,7))
 u.mem_write(0xc1121000,payload)
 u.reg_write(UC_ARM_REG_R4,0xc1121000);u.reg_write(UC_ARM_REG_R5,0);u.reg_write(UC_ARM_REG_R6,0)
 put(0xffff1f00,0xc1122000)
 assert call(0x76c4,end=0x80007458)==0x80014678
 assert set(writes)==allowed and b''.join(writes[k] for k in range(slot+1,slot+7))==payload
 print('A/B session payload verified, header preserved')
 if mode=='old':
  # Save a sparse copy for independent FAT and file-content checks.
  subprocess.run(['cp','--sparse=always',str(disk),'test/after.img'],check=True)
  with open('test/after.img','r+b') as f:
   for l,d in writes.items():f.seek(l*512);f.write(d)
for mode in ('old','new','mbr','HC','badcsd','bad8','reject16'):
 for loader in (True,False):emulate(mode,loader)
emulate('badfat',True)
original=Path('Original/DGTAPP.BIN').read_bytes()
emulate('mismatch',True)
print('All D4 simulations passed')
