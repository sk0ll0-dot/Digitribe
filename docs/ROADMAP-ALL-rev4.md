# Sk0ll0 Tek E2S apps — roadmaps rev4

How to read this: **Sim** means it was tested on the real binary in the Unicorn harness. **HW** means it was confirmed on the E2S. An item is done only when it has HW evidence.

Hardware status at rev7: the boot menu shows and picks apps, Digitribe starts from it, and all apps start and can be navigated (HW, owner's report). Everything added in rev8, rev9 and rev10 is Sim only.

---

## Boot menu (DGTBOOT, all slots)

| # | Milestone | Work | Gate |
|---|---|---|---|
| B1 | Confirm rev6 | **done (HW)** | menu navigation works on the E2S |
| B2 | Remember last app | **deferred**: needs a card write on every boot from the 8 KB menu (96 bytes free, IRQs off). Revisit only with a safe design, e.g. the menu reading a choice file written from a computer | — |
| B3 | Slot labels from card | **deferred**: no room in the 8 KB menu (96 bytes free) for a file parser | — |
| B4 | Hold-to-skip | **deferred**: PLAY already confirms at once; what the panel sends for a key held at power-on is unknown | needs a HW capture first |

Fixed limits: 8 KB image, IRQs off. Never change hook58 or SYSTEM.VSB.

---

## Digitribe (slot 1)

Kept on its own track (build 92 line). This roadmap does not touch DGTAPP/DGTEXT.

---

## Games (slot 2)

| # | Milestone | Work | Gate |
|---|---|---|---|
| G1 | Confirm rev6 navigation | **done (HW)** | |
| G2 | High scores | **done (Sim, rev8)**: GAMESCOR.DAT, Flux and Snake best, Rally wins | Sim passed. HW pending |
| G3 | Sound | **done (Sim, rev9)**: DG2EXT.BIN blip synth, MFX on/off; Games now uses DG2APP/DG2EXT names | HW: sound, and no hang without DG2EXT |
| G4 | Game 5 | **done (Sim, rev10)**: Pad Echo (repeat a growing phrase on pads 1–8), best in GAMESCOR slot 5 | HW: pad feel, tone timing |

---

## VJ (slot 3)

VJ 01 stays available. VJ 02 follows `Sk0ll0-Tek-VJ-02-design.md` and uses protocol 0.1, which is never mixed with VJ 01's mapping.

| # | Milestone | Work | Gate |
|---|---|---|---|
| V1 · Bench | **done (Sim, rev7)** | one RGB track, 16 steps, internal clock 120 BPM, base + accent + fade, master, latched blackout, heartbeat, protocol 0.1 output, bridge simulator | Sim: exact bytes, starts dark, 1 s timeout blacks out, no auto-rearm. HW: LCD + MIDI monitor |
| V2 · Sequencer | **done (Sim, rev8)**: 16 tracks, 1–128 steps, independent lengths, 8 scenes, next-bar one-bar blends, MIDI clock in | Sim: Verse/Chorus example, 7 against 16 steps, clock loss fades to black |
| V3 · Storage | **done (Sim, rev8)**: VJSHOW.DAT, two 8-sector copies, header written last | Sim: interrupted save recovery; never touches Digitribe or Games files |
| V4 · Audio | **done (Sim, rev9)**: DG3EXT.BIN analysis (bass/mid/high, kick hits, gate), EG knob amount | HW: silence, tones, clipping, timing with audio off |
| V5 · Stage | physical bridge + fixtures, optional projector mirror | HW: full set without a computer |

Open questions: which bridge hardware, and which button is the always-on blackout (STOP is used for now).

---

## Touch FX (slot 4)

| # | Milestone | Work | Gate |
|---|---|---|---|
| T1 · Snapshots | **done (Sim, rev7)** | 8 RAM snapshots of the whole patch: hold WRITE + pad 1–8 to store, hold REC + pad 1–8 to recall | Sim: store/recall round trip, every param resent to the DSP |
| T2 · Patch storage | **done (Sim, rev8)**: DG4PATCH.DAT, two checksummed copies | Sim: corrupt file means defaults, no hang |
| T3 · Tempo | **done (Sim, rev9)**: BPM, tap, MIDI clock, SYNC for Echo/Dub/Tremolo/Gate (rate, not phase) | Sim + HW |
| T4 · New inserts | **done (Sim, rev10)**: Reverb (4 combs + 2 allpasses, X size, Y damping) and Pitch (±12 semitones, two-tap shifter), on the dial after Edge | Host + Blackfin sim: tail decays, size works, pitch peaks within 3 %. HW: listen, CPU load with 4 reverbs |
| T5 · Live check | full HW pass of the Touch FX guide | HW |

---

## Order

Done: B1, G1 (HW); T1, V1 (Sim rev7); T2, V2, V3, G2 (Sim rev8); T3, V4, G3 (Sim rev9); T4, G4 (Sim rev10).
Deferred: B2, B3, B4 (8 KB boot menu limits).
Next: HW passes. Every item marked Sim (rev8-rev10) needs the owner's E2S:
V5 / T5, then sound of T4 and G3, saves (G2, T2, V3), VJ 02 with a MIDI monitor.
Nothing new is planned until HW results come back.
