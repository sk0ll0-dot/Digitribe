## Digitribe 92 · media files rev2 (DTTAKES.DGT + DTSAMPLE.DGT)

Two empty card files for Digitribe 92 alpha 7 fix5. Without them the machine says "No DTTAKES.DGT" or "No DTSAMPLE.DGT"; everything else works without them.

| File | Size | For |
|---|---|---|
| `DTTAKES.DGT` | 590,336 bytes | 64 take slots (MENU › Take save / load) |
| `DTSAMPLE.DGT` | 1,180,160 bytes | 256-sample bank (MENU › Bank load, Studio USB sample upload) |

### Install
1. Power off, card out, back up the card.
2. Copy both files from `CARD-ROOT/` to the card root, next to `DGTAPP.BIN`. Don't rename or resize them.
3. **Only if the card doesn't have them yet.** Copying over an existing file erases your takes or samples.

### Tested
Emulator with the real fix5 firmware, on FAT32 cards with 512 B and 1 KB clusters: an empty bank says "Empty sample", a sample uploaded over USB is stored and loads back byte for byte; an empty take slot says "Empty take", a take saves and loads back byte for byte; the card passes fsck after the writes. **Not yet tested on hardware.**

Sk0ll0 Tek · AGPL-3.0-or-later
