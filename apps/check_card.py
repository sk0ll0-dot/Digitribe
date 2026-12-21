"""Read-only Digitribe slot check. Run python check_card.py /path/to/card"""
import sys,zlib,struct
from pathlib import Path
root=Path(sys.argv[1])
def read(name,sizes):
 p=root/name
 if p.stat().st_size not in sizes:raise ValueError(f'{name} has unexpected size')
 return p.read_bytes()
def crc(b):return zlib.crc32(b)
def valid(s,ext):
 if s[:4]!=(b'DGX1' if ext else b'DGT1'):return False
 n,c,inv=struct.unpack_from('<III',s,4 if ext else 8)
 if not (0<n<=130560 and c^inv==0xffffffff and crc(s[512:512+n])==c):return False
 return ext or (n>=256 and n%4==0 and s[4:8]==bytes.fromhex('00000080') and s[512:516]==bytes.fromhex('9c009fe5') and not any(s[24:512]) and not any(s[512+n:]))
def slots(name,ext):
 data=read(name,[262144] if ext else [131072,262144])
 ok=[label for i,label in enumerate('AB') if valid(data[i*131072:(i+1)*131072],ext)]
 if not ok:raise ValueError(f'{name} has no valid slot')
 print(name,'valid',','.join(ok))
try:
 if (root/'DGTSAFE.TXT').exists():raise ValueError('DGTSAFE.TXT blocks launch')
 if read('DIGIBOOT.DGT',[512])!=b'DIGITRIBE-S35-01'.ljust(512,b'\0'):raise ValueError('Marker mismatch')
 read('DGTLOG/BOOT.TXT',[2048])
 boot=read('KORG/hacktribe/DGTBOOT.BIN',[8192])
 if boot[-8:-4]!=b'DGB1' or crc(boot[:-4])!=int.from_bytes(boot[-4:],'little'):raise ValueError('Boot CRC failed')
 if boot!=next(q for q in (Path(__file__).parent/'SD-ROOT/KORG/hacktribe/DGTBOOT.BIN',Path(__file__).parent.parent/'bootloader/SD-ROOT/KORG/hacktribe/DGTBOOT.BIN') if q.exists()).read_bytes():raise ValueError('Selector differs from package')
 for i in 'T2345678':
  prefix='DG'+i
  if i!='T' and not (root/(prefix+'APP.BIN')).exists():continue
  slots(prefix+'APP.BIN',False)
  if i=='T' or (root/(prefix+'EXT.BIN')).exists():slots(prefix+'EXT.BIN',True)
 print('File checks passed. FAT chains, DSP pairing and hardware remain unverified.')
except (OSError,ValueError) as e:sys.exit(str(e))
