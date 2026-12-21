
# Digitribe · Electribe 2 REBORN
<img width="528" height="272" alt="2" src="https://github.com/user-attachments/assets/bb93d5d3-4137-4322-bb0d-a8ec7799b35c" />
<img width="528" height="272" alt="1" src="https://github.com/user-attachments/assets/acb46142-69c2-495c-9a1f-6176a709180d" />

**Publisher: Sk0ll0 Tek** · **Digitribe 92 alpha 7 fix5** · boot menu + 8 apps · Studio 2.5 rev5 · Experimental

**BUONASSSSEEEEEEEEEEEEEEEEERAAAA** 

# NONE OF THIS COULD HAVE BEEN DONE WITHOUT BANGCORRUPT BREAKING THE CHAINS OF THE ELECTRIBE IN THE FIRST PLACE, NEVER FORGET THIS

Digitribe is alternative firmware for the KORG Electribe 2 Sampler (E2S) and Electribe 2 Synth (e2). Digitribe Studio is its desktop companion. It sets up the E2S, edits sounds, maps ten-hit kits, backs up projects and reads diagnostics. Studio never writes the E2S internal flash.
<img width="5120" height="3840" alt="IMG260514-172551-000014F" src="https://github.com/user-attachments/assets/6c89c8d5-2333-476c-b758-acfbf3c03b43" />
## Download

All files are on the **[latest release](https://github.com/sk0ll0-dot/Digitribe-Electribe-2-REBORN/releases/latest)**.

| File | What it is | Who needs it |
|---|---|---|
| [Digitribe-Studio-2.5-91r2-rev5-Windows.zip](https://github.com/sk0ll0-dot/Digitribe-Electribe-2-REBORN/releases/latest/download/Digitribe-Studio-2.5-91r2-rev5-Windows.zip) · [Linux](https://github.com/sk0ll0-dot/Digitribe-Electribe-2-REBORN/releases/latest/download/Digitribe-Studio-2.5-91r2-rev5-Linux.zip) · [macOS](https://github.com/sk0ll0-dot/Digitribe-Electribe-2-REBORN/releases/latest/download/Digitribe-Studio-2.5-91r2-rev5-macOS.zip) | **Studio**, the PC app: dual boot, USB boot, sounds, kits, backups | Everyone, once to install |
| [Digitribe92a7-fix5-SD-CARD-rev2.zip](https://github.com/sk0ll0-dot/Digitribe-Electribe-2-REBORN/releases/latest/download/Digitribe92a7-fix5-SD-CARD-rev2.zip) | **SD card files**: boot menu, Digitribe 92 fix5, Games, VJ, Touch FX | New card, or adding the boot menu |
| [Digitribe92a7-fix5-UPDATE-rev2.zip](https://github.com/sk0ll0-dot/Digitribe-Electribe-2-REBORN/releases/latest/download/Digitribe92a7-fix5-UPDATE-rev2.zip) | **USB update** to 92 fix5, with its updater page | Already on Digitribe 88–92 |
| [SHA256SUMS-v92a7-fix5-rev2.txt](https://github.com/sk0ll0-dot/Digitribe-Electribe-2-REBORN/releases/latest/download/SHA256SUMS-v92a7-fix5-rev2.txt) | Checksums | Optional |

No KORG firmware, `SYSTEM.VSB` or Hacktribe patch is included. Get them from [KORG Support](https://www.korg.com/us/support/download/) and the [Hacktribe repository](https://github.com/bangcorrupt/hacktribe).

## Install

Back up your SD card first.

**1. Once: make the Electribe start Digitribe from the card** (stock KORG or Hacktribe; E2S or e2 synth)
1. Extract the Studio ZIP and start it: `Digitribe.exe` (Windows: More info → Run anyway), `Digitribe.app` (macOS: right-click → Open the first time) or `./Digitribe` (Linux). It opens in Chrome, Edge or Chromium; allow MIDI with SysEx.
2. **Dual boot** tab: choose *Sampler (E2S)* or *Synth (e2)*, then give your `SYSTEM.VSB`: KORG E2S 2.02 plus `hacktribe-2.patch`, or Hacktribe 2.
3. Copy the files Studio makes to the card and run the system update on the Electribe, as for Hacktribe. Keep the `RESTORE` backup.

**2. The SD card**
1. Extract `Digitribe92a7-fix5-SD-CARD-rev2.zip`.
2. Copy everything in `SD-ROOT/` to the card root.
3. New card only: also copy `NEW-CARD-ONLY/*` (empty save files; on a used card they would overwrite your patterns).
4. Card in while off, switch on. Pick an app with a pad or the knob, press PLAY.

**Already on Digitribe 88–92?** Extract `Digitribe92a7-fix5-UPDATE-rev2.zip` and follow `HOW-TO-UPDATE-92a7-fix5-rev1.txt` (USB, no card swap).

Something wrong? Card out and switch on: plain Hacktribe starts. See the [debrick guide](docs/Digitribe-Debrick-91r2-rev1.txt).

## Boot menu + apps

One SD card, eight apps. Switch on, turn the knob, press PLAY.

[![Digitribe running on an E2S](screens/Digitribe-on-E2S-photo-rev1.png)](https://www.instagram.com/reel/DhGxUEIInZr/) ![Boot menu](screens/BootMenu-rev1.png)

**[▶ Watch it played on an E2S](https://www.instagram.com/reel/DhGxUEIInZr/)**

| Pad | App |
|---|---|
| 1 | **Digitribe** 92 alpha 7 fix5: 8 pages, 128 steps |
| 2 | **Games**: Snake, Rally, Flux, Hakken, Pad Echo and a Tribo pet |
| 3 | **VJ**: MIDI visuals for a projector page (USB MIDI) |
| 4 | **Touch FX**: XY pad effects, with Reverb and Pitch |
| 5–8 | Hello example and free slots for your own apps |

**[How the boot menu works](docs/BOOTLOADER.md)** · **[Make your own app](docs/HOW-TO-CODE-A-BOOT-APP-rev2.txt)** · [Controls map](digitribe/DIGITRIBE-CONTROLS-MAP-92-rev1.txt) · [Full feature guide](docs/FULL-FEATURE-GUIDE-rev10-rev1.png)

## What's new

**Digitribe 92 alpha 7 fix5**
* No zipper noise: Level, Tone, Resonance, Send and Mix glide.
* No `DT128S.DGT` on the card? It warns you (a PC is safer), then SHIFT+WRITE creates it.

![Save file warning](screens/Digitribe-fix5-SaveWarning-rev1.png)

**Studio 2.5 rev5**
* e2 synth dual boot fixed. Earlier Studios gave every synth file the synth header, which an e2 already on Hacktribe refuses. Now the card carries both: synth header for KORG synth firmware, sampler header for Hacktribe. Made a synth card before? Make it again.

**Know before you try**
* 92 doesn't read projects saved in 88–91. They stay on the card.
* Takes and the 1024K sample bank need `DTTAKES.DGT` and `DTSAMPLE.DGT`: get them from the media release, [`Digitribe92-MEDIA-FILES-rev2.zip`](media/Digitribe92-MEDIA-FILES-rev2.zip). Copy them only to a card that doesn't have them yet.

## Status

| Item | Evidence |
|---|---|
| Dual boot, boot menu, Digitribe 92 fix2 | Run on the developer's E2S |
| Digitribe fix3–fix5 | Simulation-tested, not yet on hardware |
| Studio rev5 | Full page test (80/80) through the Linux app. Windows and macOS: built, not run, unsigned |
| **e2 synth (anything)** | **Untested on hardware** |

## Repository

| Folder | Contents |
|---|---|
| `studio/` | Studio rev5 apps and the full Studio manual |
| `bootloader/` | the boot menu (`SD-ROOT/KORG/hacktribe/DGTBOOT.BIN`) and its notes |
| `apps/` | `SD-ROOT/` card files, `CARD-ONCE/` blank saves, VJ 02 alternative, Hello example, `check_card.py` |
| `digitribe/` | 92 fix5 update files, updater page, controls map, save and update guides |
| `docs/` | boot menu, app coding guide, feature guide, per-app guides, roadmap, debrick |
| `screens/` | LCD screens |
| `source/` | source of Digitribe 92 fix5, 91r2, Studio rev5 and every app (boot menu source: `bootloader/`) |
| `tests/` | test logs |
| `tools/release.py` | release checks (firmware headers, update catalog, card files) and release packaging |
| `media/` | empty `DTTAKES.DGT` + `DTSAMPLE.DGT` for takes and the sample bank |
| `release/` | version and notes of the next release |

## Report a bug

1. On the Electribe: **MENU → Self test**, press **Right**, wait for *Done*.
2. Studio → **Live logs** → **Run USB checks + export**. For Dual boot problems, also copy that tab's status text.
3. Email the JSON to **[sk0ll0tek@gmail.com](mailto:sk0ll0tek@gmail.com?subject=Digitribe%20bug%20report)**, subject *Digitribe bug report*: what you did, what happened, your computer, the Studio version, and what the Electribe starts (stock, Hacktribe or dual boot; E2S or e2).

## Credits and licence

* **Digitribe** and **Digitribe Studio**: Sk0ll0 Tek.
* Built on **Freetribe** by bangcorrupt and contributors (AGPL-3.0-or-later). Runs on **Hacktribe 2**.
* Studio soundtrack: **Team AiR – Digital Insanity (Welcome To Our World)**, a tribute. All rights belong to its authors.
* Licence: [AGPL-3.0-or-later](LICENSE). Fonts: [FONT-LICENSE.txt](FONT-LICENSE.txt).
