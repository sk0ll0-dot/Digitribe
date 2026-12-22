# Digitribe 93a2

**Sk0ll0 Tek** · KORG Electribe 2 Sampler (E2S) and Synth (e2) · SD card, FAT32, 4–32 GB · experimental

## On the card
| Pad | App |
|---|---|
| 1 | **Digitribe**: 16 parts, 128 steps, chance, trig rules, step locks, MIDI learn and CC out |
| 2 | **Games**: Pulse Rally, Flux Drop, Coil Snake, Tribogochi, Pad Echo |
| 3 | **VJ**: light sequencer, 16 RGB tracks, 8 scenes |
| 4 | **Touch FX**: 17 effects on the XY pad, 2 chains, snapshots |
| 5–8 | free for your own apps |

## Install
Back up your SD card first.

**First time** (the Electribe does not start Digitribe yet)
1. Open `install.html` in Chrome, Edge or Firefox. It works offline.
2. Pick your model and your `SYSTEM.VSB` (Hacktribe 2, or stock KORG E2S 2.02 plus `hacktribe-2.patch`). Click **Make my card ZIP**.
3. Extract the ZIP to the root of the card. New card: also copy everything inside `NEW-CARD-ONLY/`.
4. Run the system update on the Electribe, as for Hacktribe. Keep `KORG/hacktribe/RESTORE`.

**Already dual boot:** copy everything inside `SD-CARD/` to the card root and overwrite. Saves are not touched.

Switch on with the card in. Press a pad, or turn the dial and press PLAY. Card out: plain Hacktribe.

Never copy `NEW-CARD-ONLY/` onto a used card: it erases your saves.

## VJ
On the Electribe: turn the master low, press **WRITE** to arm, **PLAY** to run, **STOP** to fade, **EXIT** to black out. **MENU** changes mode; hold **WRITE** + pad 1–8 to store a scene.

On the PC: open `VJ-PC/VJ.html` (details in `VJ-PC/README.md`). Connect USB, click **MIDI**, pick the Electribe. Audio input, your own picture, fractals, kaleidoscope and an OBS overlay are built in.

## Also here
`docs/` overview, VJ Studio and FX sheets · `source/` app and boot loader source

No KORG firmware or Hacktribe patch is included. Built on Freetribe by bangcorrupt and contributors. AGPL-3.0-or-later. Runs on Hacktribe 2.
