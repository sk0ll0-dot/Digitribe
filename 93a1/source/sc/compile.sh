set -eu
arm-none-eabi-gcc -mcpu=arm926ej-s -mthumb -Os -ffreestanding -nostdlib -Wl,-T,app.ld,-Map,app.map entry.S app.c -o app.elf
arm-none-eabi-objcopy -j .early -O binary app.elf early.bin
arm-none-eabi-objcopy -j .late -O binary app.elf late.bin
