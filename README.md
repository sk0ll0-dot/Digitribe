# Digitribe · Electribe 2 REBORN


**Publisher: Sk0ll0 Tek** · **NEW: Digitribe 93a1 · DIGIBOOT** · stable line 92 alpha 7 fix5 · Studio 2.5 rev5 · Experimental

**BUONASSSSEEEEEEEEEEEEEEEEERAAAA** 
<img width="1122" height="1402" alt="image" src="https://github.com/user-attachments/assets/232194a5-08ee-4403-ad24-cb0576cd7641" />

# NONE OF THIS COULD HAVE BEEN DONE WITHOUT BANGCORRUPT BREAKING THE CHAINS OF THE ELECTRIBE IN THE FIRST PLACE, NEVER FORGET THIS

Digitribe is alternative firmware for the KORG Electribe 2 Sampler (E2S) TESTED by sk0ll0 and Electribe 2 Synth (e2) TESTED by n1c0cr4nk. Digitribe Studio is its desktop companion. It sets up the E2S, edits sounds, maps ten-hit kits, backs up projects and reads diagnostics. Studio never writes the E2S internal flash. 

## 🆕 Digitribe 93a1 · DIGIBOOT — new SD card in 3 steps

1. Download **one** ZIP for your card:

| Your SD card | Download | Starts |
|---|---|---|
| **4–32 GB** (16 GB tested on an e2 synth) | **[SDHC pack](https://github.com/sk0ll0-dot/Digitribe/raw/main/93a1/Digitribe93a1-SD-SDHC-4to32GB.zip)** | DIGIBOOT menu: Digitribe, Games, VJ, Touch FX |
| **1 GB** (old standard SD) | **[1 GB pack](https://github.com/sk0ll0-dot/Digitribe/raw/main/93a1/Digitribe93a1-SD-1GB.zip)** | Digitribe directly |

2. Format the card **FAT32** (this erases it; on the 1 GB card use 4 KB clusters) and unzip the pack straight onto it.
3. Insert with the Electribe off, then switch on.

**Empty card only.** On a card you already use, the pack would overwrite your saves: follow the [93a1 upgrade guide](93a1/README.md#already-have-a-working-93a1-card).

The Electribe must already have the Digitribe dual boot: see [Install](#install), step 1.

![DIGIBOOT screens](93a1/DIGIBOOT.png)

"SD unavailable"? Copy the two files in [`93a1/ADD-IF-MISSING/`](93a1/ADD-IF-MISSING) to the card root, only if they are not there.

Experimental: the new splash screens were checked in emulation only. [Full 93a1 guide](93a1/README.md) · [SD findings and STOP codes](93a1/FINDINGS.md)

## Download

The sections below are for **92 alpha 7 fix5**. Everything is in this repository: click a file, then **Download raw file** (↓). Or grab it all: **[Download ZIP](https://github.com/sk0ll0-dot/Digitribe/archive/refs/heads/main.zip)**.

| File | What it is | Who needs it |
|---|---|---|
| [Windows](https://github.com/sk0ll0-dot/Digitribe/blob/main/studio/Digitribe-Studio-2.5-91r2-rev5-Windows.zip) · [Linux](https://github.com/sk0ll0-dot/Digitribe/blob/main/studio/Digitribe-Studio-2.5-91r2-rev5-Linux.zip) · [macOS](https://github.com/sk0ll0-dot/Digitribe/blob/main/studio/Digitribe-Studio-2.5-91r2-rev5-macOS.zip) · [Manual (PDF)](https://github.com/sk0ll0-dot/Digitribe/blob/main/studio/Studio-Manual.pdf) | **Studio 2.5 rev5**, the PC app: dual boot, USB boot, sounds, kits, backups | Everyone, once to install |
| [`apps/SD-ROOT/`](https://github.com/sk0ll0-dot/Digitribe/tree/main/apps/SD-ROOT) + [`bootloader/SD-ROOT/`](https://github.com/sk0ll0-dot/Digitribe/tree/main/bootloader/SD-ROOT) | **SD card files**: boot menu, Digitribe 92 fix5, Games, VJ, Touch FX | New card, or adding the boot menu |
| [`apps/CARD-ONCE/`](https://github.com/sk0ll0-dot/Digitribe/tree/main/apps/CARD-ONCE) | Empty save files | New card only |
| [`digitribe/UPDATE/`](https://github.com/sk0ll0-dot/Digitribe/tree/main/digitribe/UPDATE) · [updater page](https://github.com/sk0ll0-dot/Digitribe/blob/main/digitribe/Studio-Audio-92a7-fix5-rev1.html) | **USB update** to 92 fix5 | Already on Digitribe 88–92 |
| [SHA256SUMS.txt](https://github.com/sk0ll0-dot/Digitribe/blob/main/SHA256SUMS.txt) | Checksums | Optional |

No KORG firmware, `SYSTEM.VSB` or Hacktribe patch is included. Get them from [KORG Support](https://www.korg.com/us/support/download/) and the [Hacktribe repository](https://github.com/bangcorrupt/hacktribe).

## Install

Back up your SD card first.

**1. Once: make the Electribe start Digitribe from the card** (stock KORG or Hacktribe; E2S or e2 synth)
1. Extract the Studio ZIP and start it: `Digitribe.exe` (Windows: More info → Run anyway), `Digitribe.app` (macOS: right-click → Open the first time) or `./Digitribe` (Linux). It opens in Chrome, Edge or Chromium; allow MIDI with SysEx.
2. **Dual boot** tab: choose *Sampler (E2S)* or *Synth (e2)*, then give your `SYSTEM.VSB`: KORG E2S 2.02 plus `hacktribe-2.patch`, or Hacktribe 2.
3. Copy the files Studio makes to the card and run the system update on the Electribe, as for Hacktribe. Keep the `RESTORE` backup.

**2. The SD card**
1. Copy the contents of [`bootloader/SD-ROOT/`](https://github.com/sk0ll0-dot/Digitribe/tree/main/bootloader/SD-ROOT) (the `KORG/hacktribe/DGTBOOT.BIN` boot menu) and [`apps/SD-ROOT/`](https://github.com/sk0ll0-dot/Digitribe/tree/main/apps/SD-ROOT) to the card root.
2. New card only: also copy [`apps/CARD-ONCE/`](https://github.com/sk0ll0-dot/Digitribe/tree/main/apps/CARD-ONCE) files (empty save files; on a used card they would overwrite your patterns).
3. Card in while off, switch on. Pick an app with a pad or the knob, press PLAY.

Full card guide: [SD-CARD-READ-ME-FIRST.txt](https://github.com/sk0ll0-dot/Digitribe/blob/main/release/SD-CARD-READ-ME-FIRST.txt).

**Already on Digitribe 88–92?** Use the files in [`digitribe/UPDATE/`](https://github.com/sk0ll0-dot/Digitribe/tree/main/digitribe/UPDATE) and follow [HOW-TO-UPDATE-92a7-fix5-rev1.txt](https://github.com/sk0ll0-dot/Digitribe/blob/main/digitribe/HOW-TO-UPDATE-92a7-fix5-rev1.txt) (USB, no card swap).

Something wrong? Card out and switch on: plain Hacktribe starts. See the [debrick guide](https://github.com/sk0ll0-dot/Digitribe/blob/main/docs/Digitribe-Debrick-91r2-rev1.txt).

## Boot menu + apps

One SD card, eight apps. Switch on, turn the knob, press PLAY.

[![Digitribe running on an E2S](https://raw.githubusercontent.com/sk0ll0-dot/Digitribe/main/screens/Digitribe-on-E2S-photo-rev1.png)](https://www.instagram.com/reel/DhGxUEIInZr/) ![Boot menu](https://raw.githubusercontent.com/sk0ll0-dot/Digitribe/main/screens/BootMenu-rev1.png)

**[▶ Watch it played on an E2S](https://www.instagram.com/reel/DhGxUEIInZr/)**

| Pad | App |
|---|---|
| 1 | **Digitribe** 92 alpha 7 fix5: 8 pages, 128 steps |
| 2 | **Games**: Snake, Rally, Flux, Hakken, Pad Echo and a Tribo pet |
| 3 | **VJ**: MIDI visuals for a projector page (USB MIDI) |
| 4 | **Touch FX**: XY pad effects, with Reverb and Pitch |
| 5–8 | Hello example and free slots for your own apps |

**[How the boot menu works](https://github.com/sk0ll0-dot/Digitribe/blob/main/docs/BOOTLOADER.md)** · **[Make your own app](https://github.com/sk0ll0-dot/Digitribe/blob/main/docs/HOW-TO-CODE-A-BOOT-APP-rev2.txt)** · [Controls map](https://github.com/sk0ll0-dot/Digitribe/blob/main/digitribe/DIGITRIBE-CONTROLS-MAP-92-rev1.txt) · [Full feature guide](https://github.com/sk0ll0-dot/Digitribe/blob/main/docs/FULL-FEATURE-GUIDE-rev10-rev1.png)

## What's new

**Digitribe 92 alpha 7 fix5**
* No zipper noise: Level, Tone, Resonance, Send and Mix glide.
* No `DT128S.DGT` on the card? It warns you (a PC is safer), then SHIFT+WRITE creates it.

![Save file warning](https://raw.githubusercontent.com/sk0ll0-dot/Digitribe/main/screens/Digitribe-fix5-SaveWarning-rev1.png)

**Studio 2.5 rev5**
* e2 synth dual boot fixed. Earlier Studios gave every synth file the synth header, which an e2 already on Hacktribe refuses. Now the card carries both: synth header for KORG synth firmware, sampler header for Hacktribe. Made a synth card before? Make it again.

**Know before you try**
* 92 doesn't read projects saved in 88–91. They stay on the card.
* Takes and the 1024K sample bank need `DTTAKES.DGT` and `DTSAMPLE.DGT`: get them from the media release, [`Digitribe92-MEDIA-FILES-rev2.zip`](https://github.com/sk0ll0-dot/Digitribe/blob/main/media/Digitribe92-MEDIA-FILES-rev2.zip). Copy them only to a card that doesn't have them yet.

## Status

| Item | Evidence |
|---|---|
| 93a1 card setups (16 GB on e2 synth, 4 GB, 1 GB) | Run on hardware, before the new splash screens |
| Dual boot, boot menu, Digitribe 92 fix2 | Run on the developer's E2S |
| Digitribe fix3–fix5 | Simulation-tested, not yet on hardware |
| Studio rev5 | Full page test (80/80) through the Linux app. Windows and macOS: built, not run, unsigned |
| **92 alpha 7 and Studio on the e2 synth** | **Untested on hardware** |

## Repository

| Folder | Contents |
|---|---|
| `93a1/` | 93a1 SD packs, guide, loader sources, rollback loaders, verification logs |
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
* Licence: [AGPL-3.0-or-later](https://github.com/sk0ll0-dot/Digitribe/blob/main/LICENSE). Fonts: [FONT-LICENSE.txt](https://github.com/sk0ll0-dot/Digitribe/blob/main/FONT-LICENSE.txt).
