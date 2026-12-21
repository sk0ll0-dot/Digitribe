"""Sk0ll0 Tek | Empty Digitribe 92 media files: DTTAKES.DGT (64 take slots) and DTSAMPLE.DGT (256-sample bank)."""
import struct, sys, zlib
from pathlib import Path

def header(magic, extra=b''):
    s = (magic + extra).ljust(508, b'\0')
    return s + struct.pack('<I', zlib.crc32(s))

def takes():   # takes72.h: header DTTAKE72 + 64 x (2 generations x 9 sectors), all empty
    return header(b'DTTAKE72').ljust(1153 * 512, b'\0')

def samples(): # samples70.h / media74.h: header DTSMP070, count 0 at +8, then 256 x 9 sectors
    return header(b'DTSMP070', struct.pack('<I', 0)).ljust(2305 * 512, b'\0')

if __name__ == '__main__':
    out = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
    for name, data in (('DTTAKES.DGT', takes()), ('DTSAMPLE.DGT', samples())):
        with open(out / name, 'xb') as f: f.write(data)
        print(name, len(data))
