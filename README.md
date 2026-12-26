<img width="1071" height="4732" alt="Digitribe-SHORTCUTS-93a2" src="https://github.com/user-attachments/assets/450aa347-f5e3-47b4-a881-011d13ef8c7c" />
# Digitribe · Electribe 2 REBORN

**Publisher: Sk0ll0 Tek** · **Digitribe 93a2** · experimental

**BUONASSSSEEEEEEEEEEEEEEEEERAAAA** 

# NONE OF THIS COULD HAVE BEEN DONE WITHOUT BANGCORRUPT BREAKING THE CHAINS OF THE ELECTRIBE IN THE FIRST PLACE, NEVER FORGET THIS

## ⬇ [Download Digitribe 93a2](https://github.com/sk0ll0-dot/Digitribe/releases/latest)
## E2S extras: DUUM, GAMEBOY, LOW END

Three new boot menu apps, pads 5-7: **DUUM** (an FPS, solo/duel/co-op over
MIDI), **GAMEBOY** (a Game Boy emulator with a ROM list), **LOW END** (a
story game about a rave, with drum machine sound; built as "Second Shift"
in this repo's source). Source, docs and install instructions are in the
E2S-EXTRAS release. Tested in simulation; GAMEBOY save/sound confirmed on
hardware, the rest not yet run on a real unit. Back up your card first.

One ZIP with everything: card files, installer page, VJ Studio, docs and source.

![Boot menu](https://raw.githubusercontent.com/sk0ll0-dot/Digitribe/main/screens/BootMenu-rev1.png) ![VJ](https://raw.githubusercontent.com/sk0ll0-dot/Digitribe/main/screens/VJ02-scenes-rev8.png) ![Games](https://raw.githubusercontent.com/sk0ll0-dot/Digitribe/main/screens/Games-menu.png) ![Touch FX](https://raw.githubusercontent.com/sk0ll0-dot/Digitribe/main/screens/TouchFX.png)
<img width="1071" height="2933" alt="Digitribe-FX" src="https://github.com/user-attachments/assets/bf992120-0ef2-484e-9b20-4452720d4506" />
<img width="1071" height="4990" alt="Digitribe-VJ-Studio" src="https://github.com/user-attachments/assets/55c53fa3-45d2-4481-a7ac-22b9f8df2da2" />
<img width="1071" height="2980" alt="Digitribe-overview" src="https://github.com/user-attachments/assets/7db0fd3a-e3cb-4508-ba0b-0ebb5a2bcaa8" />
<img width="1071" height="4732" alt="Digitribe-SHORTCUTS-93a2" src="https://github.com/user-attachments/assets/20ecfc03-3c7e-484f-9f56-1fad884b46e7" />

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

## Report a bug
Write to **[sk0ll0tek@gmail.com](mailto:sk0ll0tek@gmail.com?subject=Digitribe%20bug%20report)**, subject *Digitribe bug report*: what you did, what happened, E2S or e2.
