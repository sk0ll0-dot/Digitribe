# 93a1 read-only session status check in the ARM926 emulator.
from unicorn import *
from unicorn.arm_const import *
from pathlib import Path
from model import model
import struct,hashlib
img=Path('Card-data/DGTAPP.BIN').read_bytes()
assert hashlib.sha256(img).hexdigest()=='bb11b3108467c89e07c6db4b5ff73d2135719e4540cf823d1850362dc1cfe8e5'
def scan(mode,boot=False):
 u=Uc(UC_ARCH_ARM,UC_MODE_ARM);u.ctl_set_cpu_model(UC_CPU_ARM_926)
 for a,n in [(0x80000000,131072),(0xc1000000,0x200000),(0xffff0000,0x10000),(0x1c00000,0x400000)]:u.mem_map(a,n)
 u.mem_write(0x80000000,img[512:512+struct.unpack_from('<I',img,8)[0]])
 for lo,hi in [(0xcb68,0x14000),(0x17ba0,0x17ba8)]:u.mem_write(0x80000000+lo,bytes(hi-lo))
 st=model(u,'log-key1');disk=st['disk']
 root=disk[16032]
 for i,l in enumerate("AB"):
  if l not in mode:
   root[96+32*i]=229;continue
  content=bytearray(Path('Card-data/DTRIBE_'+l+'.DGT').read_bytes())
  if mode=='AB-corrupt' and i:content[0]^=1
  off=96+32*i;cl=72+i
  root[off:off+11]=('DTRIBE_'+l+'DGT').encode()
  struct.pack_into('<HI',root,off+26,cl,len(content))
  for f in (32,8032):struct.pack_into('<I',disk[f],4*cl,0xfffffff)
  for j in range(7):disk[16032+(cl-2)*8+j]=content[j*512:j*512+512]
 # Use the supplied DSP file and the first, active image in the boot test.
 ext=Path("Card-data/DGTEXT.BIN").read_bytes()
 root[160:171]=b"DGTEXT  BIN"
 struct.pack_into('<HI',root,186,128,len(ext))
 for c in range(128,192):
  for f in (33,8033):
   sec=disk.setdefault(f,bytearray(512))
   struct.pack_into('<I',sec,4*(c-128),c+1 if c<191 else 0xfffffff)
  for j in range(8):
   k=((c-128)*8+j)*512
   disk[16032+(c-2)*8+j]=bytearray(ext[k:k+512])
 if mode=='16GB':
  from volume import fixture
  actual,_=fixture()
  disk.clear();disk.update(actual)
  mode='AB'
  print("16GB image",end=' ')
 u.reg_write(UC_ARM_REG_SP,0xffff1f00)
 if boot:
  u.mem_write(struct.unpack_from('<I',img,512+0x1bf78)[0],struct.pack('<I',1))
  u.mem_write(0x800172cc,ext[4:8])
  u.mem_write(0x8000cb28,bytes(4))
  u.reg_write(UC_ARM_REG_R0,0)
  u.emu_start(0x8001bdb9,0x8001bdde,count=9000000)
  assert u.reg_read(UC_ARM_REG_PC)==0x8001bdde
  msg=bytes(u.mem_read(u.reg_read(UC_ARM_REG_R0),32)).split(b'\0')[0].decode()
  print(mode,'Auto PCM:',msg,'writes',len(st['writes']))
  assert msg==('Loading PCM' if mode=='AB' else 'SD unavailable') and not st['writes']
  return
 u.reg_write(UC_ARM_REG_R4,0)
 u.emu_start(0x8000833f,0x80008338,count=6000000)
 assert u.reg_read(UC_ARM_REG_PC)==0x80008338
 msg=bytes(u.mem_read(u.reg_read(UC_ARM_REG_R0),32)).split(b'\0')[0].decode()
 print(mode,msg,'writes',len(st['writes']))
 assert msg==('SD empty' if mode=='AB' else 'SD unavailable') and not st['writes']
for mode in ('neither','A','AB-corrupt','AB'):scan(mode)
for mode in ('neither','AB'):scan(mode,True)

if Path('test/volume.img').is_file():
 scan('16GB')
 scan('16GB',True)
