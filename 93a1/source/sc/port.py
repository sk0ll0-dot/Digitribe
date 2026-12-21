# SPDX-License-Identifier: AGPL-3.0-or-later
# Build the app from the user's unmodified Pulse10 93a1 rev3 DGTAPP.BIN.
from pathlib import Path
import zlib,struct,hashlib,subprocess
src=Path('Original/DGTAPP.BIN').read_bytes()
assert hashlib.sha256(src).hexdigest()=='bb11b3108467c89e07c6db4b5ff73d2135719e4540cf823d1850362dc1cfe8e5'
n,c=struct.unpack_from('<II',src,8)
a=bytearray(src[512:512+n])
assert zlib.crc32(a)==c and n==0x1fcd8
def word(at):return struct.unpack_from('<I',a,at)[0]
old_self=word(0x14000)
a[0x14000:0x14004]=bytes(4)
assert zlib.crc32(a)==old_self
early=Path('early.bin').read_bytes()
late=Path('late.bin').read_bytes()
assert len(early)<=0x4ad8-0x49fe and len(late)%4==0 and len(a)+len(late)<=130560
a[0x49fe:0x4ad8]=early.ljust(0xda,b'\0')
# Former CMD55 literal, now driver sector count. Zero until CMD16 succeeds.
a[0x4b34:0x4b38]=bytes(4)
a+=late
syms=subprocess.check_output(['arm-none-eabi-nm','app.elf'],text=True)
transfer=int(next(x.split()[0] for x in syms.splitlines() if x.endswith(' transfer')),16)-0x80000000
def bl(at,dest):
 d=dest-at-4
 assert -4194304<=d<4194304 and d%2==0
 return struct.pack('<HH',0xf000|((d>>12)&2047),0xf800|((d>>1)&2047))
# Application sector read, A/B session write, verified project/other sector write.
for at,command in [(0x4b5e,0x4b74),(0x76e0,0x77b4),(0x89da,0x8acc)]:
 assert word(command)==(0x2211 if at==0x4b5e else 0x2a18)
 assert a[at:at+4]==bl(at,0x4738)
 a[at:at+4]=bl(at,transfer)
assert a.count(b'build 93a1\0')==1
a=a.replace(b'build 93a1\0',b'93a1 SD D4\0')
struct.pack_into('<I',a,0x14000,zlib.crc32(a))
crc=zlib.crc32(a)
hdr=struct.pack('<4s5I',b'DGT1',0x80000000,len(a),crc,crc^0xffffffff,1)
Path('Card-data/DGTAPP.BIN').write_bytes((hdr.ljust(512,b'\0')+a).ljust(262144,b'\0'))
Path('expected.h').write_text('#define EXPECTED_CRC 0x%08xu\n'%crc)
print('D4 93a1 SDSC',len(a),hex(crc))
