# Makes the empty Sk0ll0 Tek data files that the apps save into.
#   python3 mkrec2.py            writes DG4PATCH.DAT, GAMESCOR.DAT and VJSHOW.DAT here
# Copy them to the card root once. The firmware never creates or resizes files.
import struct,zlib
def blank(magic):
    s=bytearray(512);s[:8]=magic.encode().ljust(8)[:8];struct.pack_into('<I',s,8,1)
    struct.pack_into('<I',s,508,zlib.crc32(bytes(s[:508])));return bytes(s)+bytes(512)
def blank_n(magic,n,length):
    h=bytearray(512);h[:8]=magic.encode().ljust(8)[:8]
    struct.pack_into('<IIII',h,8,1,n,length,zlib.crc32(bytes(length)))
    struct.pack_into('<I',h,508,zlib.crc32(bytes(h[:508])));return bytes(h)+bytes(512*(2*n-1))
SHOW_BYTES=8+9*16*24
if __name__=='__main__':
    open('DG4PATCH.DAT','wb').write(blank('DG4PATCH'))
    open('GAMESCOR.DAT','wb').write(blank('GAMESCOR'))
    open('VJSHOW.DAT','wb').write(blank_n('VJSHOW01',8,SHOW_BYTES))
    print('DG4PATCH.DAT 1024, GAMESCOR.DAT 1024, VJSHOW.DAT 8192 bytes')
