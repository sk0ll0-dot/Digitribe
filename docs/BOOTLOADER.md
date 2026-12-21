# The Digitribe boot loader

The boot loader is `KORG/hacktribe/DGTBOOT.BIN` on the SD card: an 8 KB menu that picks one of eight apps and starts it.
It only reads the card. It never writes to the card or to the internal flash.

![Boot menu](../screens/BootMenu.png)

## Power-on, step by step

1. **hook58**, inside your dual-boot `SYSTEM.VSB`, looks for `KORG/hacktribe/DGTBOOT.BIN`.
   With no card, or no file, the E2S boots Hacktribe as usual.
2. The menu draws the eight apps. The screen turns **yellow**.
3. You pick an app:

   | Control | Action |
   |---|---|
   | Pad 1–8 | starts that app at once |
   | Knob | moves the cursor to app 1–8 |
   | Dial, any other button | moves the cursor, restarts the countdown |
   | PLAY | starts the app under the cursor |
   | No input for 4 s | starts the app under the cursor (pad 1 at power-on) |

4. The loader checks the card (FAT32, root folder only) and loads the app file into RAM.
5. It checks the app (see below), copies it to `0x80000000`, checks the CRC again and jumps to it.
   The screen turns **cyan**: the app is running.

## Which file each pad loads

| Pad | File | Label |
|---|---|---|
| 1 | `DGTAPP.BIN` | DIGITRIBE |
| 2 | `DG2APP.BIN` | GAMES |
| 3 | `DG3APP.BIN` | VJ |
| 4 | `DG4APP.BIN` | TOUCH FX |
| 5–8 | `DG5APP.BIN` ... `DG8APP.BIN` | APP 05–08 |

No file for the chosen pad: the loader starts pad 1 (Digitribe).
DSP images (`DGTEXT.BIN`, `DGnEXT.BIN`) are loaded by the app itself, not by the loader.

## What the card needs

* `KORG/hacktribe/DGTBOOT.BIN`: the loader.
* `DIGIBOOT.DGT` (512 bytes) and the `DGTLOG` folder: the startup marker and log folder, in `apps/SD-ROOT/`. Without them the loader stops.
* At least `DGTAPP.BIN`.
* FAT32 (the usual format for 4–32 GB cards).

## The app check

An app file is 128 KB (one slot) or 256 KB (slots A and B). Each slot holds:

| Offset | Content |
|---|---|
| 0 | `DGT1` magic (`0x31544744`) |
| 4 | load address `0x80000000` |
| 8 | size `n`: 256–130560 bytes, a multiple of 4 |
| 12 | CRC-32 of the code |
| 16 | `~CRC` |
| 20 | generation (bigger = newer) |
| 24–511 | zeros |
| 512 | code, first word `0xe59f009c` |
| 512+n to the end | zeros |

With two valid slots, the newer generation wins. A damaged slot falls back to the other one.
USB updates write the other slot, so the working version stays until the new one checks out.

## If it doesn't start

* The menu doesn't appear: check that `DGTBOOT.BIN` is in `KORG/hacktribe/` and the card is FAT32.
* The menu stops instead of starting an app: a card or app check failed. The loader sends a status
  code over MIDI and waits. Recheck the card files with `apps/check_card.py`.
* Any problem at all: **take the card out and power on.** Hacktribe boots. Fix the card on a PC.

## Change the labels or build it

The source is in `bootloader/BootMenu-source-rev6.zip`. Edit `labels.txt` (9 characters each, A–Z 0–9 space . - : ?),
then run `sh build.sh`. The result is `DGTBOOT.BIN`. The rev6 source rebuilds the shipped file byte for byte.

To write your own app for pads 5–8, see [HOW-TO-CODE-A-BOOT-APP](HOW-TO-CODE-A-BOOT-APP-rev2.txt).
