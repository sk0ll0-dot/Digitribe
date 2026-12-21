# D3 retry tests.
# D2 SD command fault injection.
# D1 modification to the rev6 SD model. Checkpoint writes begin in slot 1.
import struct
from unicorn import UC_HOOK_MEM_READ,UC_HOOK_MEM_WRITE
marker=b'DIGITRIBE-S35-01'.ljust(512,b'\0')
def model(u,case):
 def put(a,v):u.mem_write(a,struct.pack('<I',v))
 put(0x01c10128,int(case=="transition"))
 put(0x01c10800,3)   # EDMA3 CC0 enabled, as under Hacktribe
 put(0x01c01020,0x30000)  # EER: MMCSD0 RX/TX events left enabled by Hacktribe
 put(0x01c10814,{"clock off":3,"disabled":0x1002}.get(case,0x1003))
 if case in ("transition","clock off","disabled","pins"):
  def forbidden(*args): raise AssertionError("MMC access without clock or pins")
  u.hook_add(UC_HOOK_MEM_READ|UC_HOOK_MEM_WRITE,forbidden,begin=0x1c40000,end=0x1c40fff)
 put(0x01c14148,0 if case=='pins' else 0x222)
 base=2048 if case in ('partition','log-good') else 0
 disk={}
 def sector(n):
  b=bytearray(512);disk[n]=b;return b
 if base:
  m=sector(0);m[450]=12;struct.pack_into('<II',m,454,base,7800000);m[510:]=b'\x55\xaa'
 b=sector(base);b[510:]=b'\x55\xaa'
 struct.pack_into('<HBHB',b,11,512,8,32,2)
 struct.pack_into('<II',b,32,7800000,8000);b[44]=2
 if case=='geometry':b[13]=3
 f=sector(base+32);struct.pack_into('<II',f,8,0xfffffff,4 if case=='chain' else 0xfffffff)
 d=sector(base+16032)
 if case!='absent':
  d[:11]=b'DIGIBOOTDGT';d[26]=3;d[29]=2
 if case=='duplicate':d[32:64]=d[:32]
 disk[base+16040]=marker if case!='bad' else bytes(512)
 start=base+16056
 if case.startswith('log'):
  struct.pack_into('<II',f,16,0xfffffff,0xfffffff)
  from pathlib import Path
  raw=bytearray(Path('Card-data/DGTAPP.BIN').read_bytes()[:131072])
  if case.startswith('log-key'):raw=bytearray(Path('Card-data/DGTAPP.BIN').read_bytes())
  if case=='log-corrupt-APP':raw[999]^=1
  if case=='log-foreign':
   import zlib
   raw[999]^=1
   crc=zlib.crc32(raw[512:512+int.from_bytes(raw[8:12],'little')])
   struct.pack_into('<II',raw,12,crc,crc^0xffffffff)
  if case=='log-address':raw[4]^=1
  if case=='log-length':raw[11]=255
  if case=='log-vector':raw[512]^=1
  if case=='log-padding':raw[-1]=1
  if case.startswith('log-ab'):
   import zlib
   def slot(src,gen,flip=0,bad=False):
    x=bytearray(src);n=int.from_bytes(x[8:12],'little')
    x[999]^=flip;c=zlib.crc32(x[512:512+n])
    struct.pack_into('<III',x,12,c^(1 if bad else 0),c^0xffffffff^(1 if bad else 0),gen);return x
   g={'log-ab-newer':(1,2,0,0),'log-ab-older':(3,2,0,0),'log-ab-wrap':(0xffffffff,0,0,0),'log-ab-badB':(1,2,0,1),
      'log-ab-badA':(9,2,1,0),'log-ab-both':(1,2,1,1),'log-ab-tornB':(1,2,0,2)}[case]
   A=slot(raw,g[0],bad=g[2]==1);B=slot(raw,g[1],flip=4,bad=g[3]==1)
   if g[3]==2:B[100000:]=bytes(len(B)-100000)   # update cut off mid-write
   raw=A+B
   state_ab=raw
  if case!='log-missing':
   d[64:75]=b'DGTAPP  BIN';d[90]=6;d[94]=4 if case.startswith(('log-ab','log-key')) else 2
  if case=='log-safe':d[96:107]=b'DGTSAFE TXT'
  if case=='log-duplicate':d[96:128]=d[64:96]
  chain=list(range(6,70 if case.startswith(('log-ab','log-key')) else 38))
  if case=='log-good':chain[1:]=reversed(chain[1:])
  for i,cl in enumerate(chain):
   struct.pack_into('<I',f,4*cl,chain[i+1] if i<len(chain)-1 else 0xfffffff)
   for j in range(8):
    k=(i*8+j)*512
    disk[base+16032+(cl-2)*8+j]=raw[k:k+512]
  if case=='log-pair':
   import zlib
   d[96:128]=d[64:96];d[98]=50;d[122]=40
   raw[999]^=1
   crc=zlib.crc32(raw[512:512+int.from_bytes(raw[8:12],'little')])
   struct.pack_into('<II',raw,12,crc,crc^0xffffffff)
   for cl in range(40,72):
    struct.pack_into('<I',f,4*cl,cl+1 if cl<71 else 0xfffffff)
    for j in range(8):
     k=((cl-40)*8+j)*512
     disk[base+16032+(cl-2)*8+j]=raw[k:k+512]
  if case=='log-loop':f[24]=6
  if case=='log-short':struct.pack_into('<I',f,24,0xfffffff)
  if case=='log-read':del disk[base+16065]
  disk[base+8032]=f[:]
  if case=='log-split':disk[base+8032][24]=9
  if case=="log-marker":disk[base+8032][12]=0
  d[32:43]=b'DGTLOG     ';d[43]=16;d[58]=4
  folder=sector(base+16048);folder[:11]=b'BOOT    TXT';folder[26]=5;folder[29]=8
  data=open('Card-data/DGTLOG/BOOT.TXT','rb').read()
  for i in range(4):disk[start+i]=bytearray(data[i*512:i*512+512])
  if case=='log-old':disk[start][:]=open('SIMULATED.TXT','rb').read()[:512]
  if case=='log-mirror':disk[base+8032][20]=0
  if case=='log-size':folder[29]=9
  if case=='log-ro':folder[11]=1
  if case=='log-dirty':disk[start+3][10]=0
 if case=='log-volume':
  from volume import fixture
  disk,start=fixture()
 state={'raw':locals().get('raw'),'q':[],'cmd':[],'writes':[],'disk':disk,'start':start}
 tx=bytearray()
 u.logstate=state
 def write(m,t,a,s,v,x):
  if a==0x1c4002c:
   tx.extend(struct.pack('<I',v))
   if len(tx)==512:
    n=state['writes'][-1]
    length=32 if case=='log-torn' else 512
    disk[n][:length]=tx[:length];tx.clear()
    put(0x1c40008,5)
   return
  if a==0x1c40034:state['arg']=v
  if a!=0x1c40030:return
  c=v&63;state['cmd'].append(c)
  assert not v&0x10000 and bool(v&0x800)==(c==24)
  assert c in (0,8,55,41,2,3,7,17,13,24)
  put(0x1c40044,{13:0x900,8:426,55:32,41:(0x80000000 if case=='sdsc' else 0xc0000000),3:65536}.get(c,0))
  put(0x1c40008,8 if case=="no card" else (0 if case=="timeout" else 7))
  fault=state.get('inject')
  if fault=='miss8' and c==8 and state['cmd'].count(8)==1:
   put(0x1c40008,16);return
  if fault=='miss8' and c==41:
   assert state['arg']==0x40ff8000 and state['cmd'].count(8)==2
  if fault=='hc-retry' and c==41 and state['cmd'].count(41)==1:
   put(0x1c40044,0x80ff8000);return
  if fault=='legacy' and c==8:
   put(0x1c40008,16);return
  if fault in ('legacy','sdsc') and c==41:
   assert state['arg']==(0x00ff8000 if fault=='legacy' else 0x40ff8000)
   put(0x1c40044,0x80ff8000);return
  if fault=='cmd55' and c==55:put(0x1c40008,16);return
  if fault=='badcrc' and c==8:put(0x1c40008,128);return
  if fault=='retry' and c==17 and state['clk'][-1]==0x11f:put(0x1c40008,8);return
  if fault=='readcrc' and c==17 and state['arg']==16065:put(0x1c40008,64);return
  if c==24:
   assert case.startswith('log') and state['arg']==start+1+len(state['writes'])<start+4 and len(tx)==32
   state['writes'].append(state['arg'])
   put(0x1c40008,8 if case=='log-reject' else 0 if case=='log-timeout' else 517)
  if c==17:
   if state['arg'] not in disk or case=='io' or (case=='log-fastfail' and state['clk'] and state['clk'][-1]==0x107):put(0x1c40008,8);return
   state['q']=list(struct.unpack('<128I',disk[state['arg']]))
   put(0x1c40008,1029)
 state['clk']=[]
 def clk(m,t,a,s,v,x):state['clk'].append(v)
 u.hook_add(UC_HOOK_MEM_WRITE,clk,begin=0x1c40004,end=0x1c40007)
 def read(m,t,a,s,v,x):put(a,state['q'].pop(0))
 u.hook_add(UC_HOOK_MEM_WRITE,write,begin=0x1c4002c,end=0x1c40037)
 u.hook_add(UC_HOOK_MEM_READ,read,begin=0x1c40028,end=0x1c4002b)
 return state
