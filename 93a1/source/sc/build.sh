set -eu
# Run from a fresh local build directory with a copy of the card files.
# D1 modification to BootMenu rev6 for 93a1. See ../BUILD.md.
set -eu
sh compile.sh
python3 port.py
python3 knot.py
arm-none-eabi-gcc -mcpu=arm926ej-s -fno-jump-tables -I. -marm -Os -fno-tree-switch-conversion -ffreestanding -nostdlib -Wl,-T,link.ld start.S finish.c check.c -o beat.elf
arm-none-eabi-objcopy -O binary --pad-to 0x80002000 beat.elf beat.bin
python3 -c "import zlib,struct;p='beat.bin';b=bytearray(open(p,'rb').read());assert len(b)==8192 and not any(b[8184:]);b[8184:8188]=b'DGB1';struct.pack_into('<I',b,8188,zlib.crc32(b[:8188]));open(p,'wb').write(b)"
cp beat.bin Card-data/KORG/hacktribe/DGTBOOT.BIN
