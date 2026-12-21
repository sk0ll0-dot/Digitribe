# SPDX-License-Identifier: AGPL-3.0-or-later
"""Read the start of our freshly formatted, sparse 16 GB FAT32 test image."""
from pathlib import Path
import struct
def fixture():
    with Path("test/volume.img").open("rb") as f:
        area=f.read(32*1024*1024)
    disk={i//512:area[i:i+512] for i in range(0,len(area),512)}
    boot=disk[0]
    spc=boot[13]
    data=struct.unpack_from('<H',boot,14)[0]+boot[16]*struct.unpack_from('<I',boot,36)[0]
    def locate(folder,name):
        for i in range(folder,folder+spc):
            for j in range(0,512,32):
                e=disk[i][j:j+32]
                if e[:11]==name:
                    cl=struct.unpack_from('<H',e,20)[0]*65536+struct.unpack_from('<H',e,26)[0]
                    return data+(cl-2)*spc
        raise AssertionError(name)
    root=data+(struct.unpack_from('<I',boot,44)[0]-2)*spc
    log=locate(locate(root,b'DGTLOG     '),b'BOOT    TXT')
    assert b''.join(disk[log+i] for i in range(4))==Path("Card-data/DGTLOG/BOOT.TXT").read_bytes()
    return disk,log
