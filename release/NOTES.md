## Digitribe 92 alpha 7 fix5 · boot menu + 8 apps · Studio 2.5 rev5

One SD card, eight apps: Digitribe, Games, VJ, Touch FX and free slots for your own. Switch on, turn the knob, press PLAY.

### Which file do I need?

| File | What it is | Who needs it |
|---|---|---|
| `Digitribe-Studio-2.5-91r2-rev5-Windows.zip` / `-Linux.zip` / `-macOS.zip` | Studio, the PC app: dual boot, USB boot, sounds, kits, backups | Everyone, once to install |
| `Digitribe92a7-fix5-SD-CARD-rev2.zip` | SD card files: boot menu, Digitribe 92 fix5, Games, VJ, Touch FX | New card, or adding the boot menu |
| `Digitribe92a7-fix5-UPDATE-rev2.zip` | USB update to 92 fix5, with its updater page | Already on Digitribe 88–92 |
| `SHA256SUMS-v92a7-fix5-rev2.txt` | Checksums | Optional |

### Install (back up your card first)

**Once:** start Studio → **Dual boot** → choose *Sampler (E2S)* or *Synth (e2)* → give your `SYSTEM.VSB` (KORG E2S 2.02 + `hacktribe-2.patch`, or Hacktribe 2). Copy the result to the card and run the system update on the Electribe.

**Card:** copy `SD-ROOT/*` to the card root. New card only: also `NEW-CARD-ONLY/*`. Switch on, pick an app, press PLAY.

**Already on Digitribe:** follow `HOW-TO-UPDATE-92a7-fix5-rev1.txt` in the UPDATE zip.

Problem? Card out, switch on: plain Hacktribe starts.

### New
* **Boot menu + apps**: pads 1–4 Digitribe, Games, VJ, Touch FX; 5–8 for your own apps. Tutorial in the repo: `docs/HOW-TO-CODE-A-BOOT-APP-rev2.txt`.
* **Digitribe fix5**: no zipper noise on Level, Tone, Resonance, Send and Mix. Makes its own save file if missing (SHIFT+WRITE, after a warning).
* **Studio rev5**: e2 synth dual boot fixed. Made a synth card with an older Studio? Make it again.

### Status
* Dual boot, boot menu and Digitribe 92 run on the developer's E2S. fix3–fix5: simulation-tested only.
* **e2 synth: untested on hardware.** Please report what yours shows.
* Windows and macOS Studio: built, not run natively, unsigned.

No KORG firmware, SYSTEM.VSB or Hacktribe patch included.
Built on Freetribe (AGPL-3.0-or-later) and Hacktribe 2 by bangcorrupt. Sk0ll0 Tek.
