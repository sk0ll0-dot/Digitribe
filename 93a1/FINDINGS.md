# Digitribe 93a1 · SD findings

[Back to the installation guide](README.md)

## What worked on hardware

| Card | Observed result | Static pack |
|---|---|---|
| **16 GB** | **Tested and working on the Electribe 2 Synth (E2).** | Use `01-SDHC`. |
| 4 GB SDHC | Booted and saved files. The session screen could still report “SD unavailable”. | Use `01-SDHC` and check both session files. |
| 1 GB standard SD | The dedicated D4 build was reported working after the earlier high-capacity loader failed. | Use `02-SDSC-1GB`, FAT32 with 4 KiB clusters. |

These reports cover the card setups before the new splash and title. The rebuilt DIGIBOOT screens have been checked in emulation. Physical display timing, audio and a complete project save, power cycle and reload with these new loaders still need a hardware check.

The 16 GB result applies to that tested card. Its exact label was unclear. It does not establish support for SDXC generally. A simulated 64 GB FAT32 layout reached the app. No successful physical 64 GB or 128 GB test is recorded.

## Why saving could work while the screen said “SD unavailable”

The 93a1 rev3 export supplied `DT128P.DGT` and `DT128S.DGT` but omitted a second pair used by the session and automatic PCM loading paths. Each session file is 3,584 bytes. The initial headers are `DIGITRIBE_A_V1` and `DIGITRIBE_B_V1`, respectively.

| Session files at card root | Observed in the 93a1 ARM test |
|---|---|
| Neither, A only, or a damaged B header | SD unavailable |
| Both valid and blank | SD empty |
| Neither during automatic PCM startup | SD unavailable |
| Both valid during automatic PCM startup | Loading PCM |

Both fresh-card folders now contain `DTRIBE_A.DGT` and `DTRIBE_B.DGT`. For an existing card, add only missing files from `ADD-IF-MISSING/`. If both are already there, preserve them, check the exact paths, sizes and headers on a backup, and check the card for filesystem errors. A pair of blank templates cannot recover a lost session.

## Why 1 GB needs its own build

The high-capacity path uses sector numbers. The 1 GB card uses byte addresses. Changing the filesystem alone leaves this difference in place.

* **SDHC, based on D3.** A missed CMD8 triggers a fresh attempt. The loader requires a valid interface response and confirmation of high-capacity mode in ACMD41 before sector reads. It retries at a slower clock.
* **SDSC, based on D4.** A legacy CMD8 response timeout is handled separately. The loader and app validate the OCR response, CSD v1 geometry, capacity and CMD16 for 512-byte transfers. They check bounds and translate sectors to byte addresses. This covers app reads, session writes and project writes. The loader checks the paired app CRC. Only Digitribe was adapted.

## Blue screen, STOP codes and an empty log

If Hacktribe still boots with the card removed, first check the card layout and loader. If DIGIBOOT never appears, the installed system may have failed to read `KORG/hacktribe/DGTBOOT.BIN` or the inherited display setup may be unavailable. A screen color alone cannot identify the failed step.

| Code | What to check |
|---|---|
| 069 / 070 | SD command error or transfer timeout. Photograph both attempts with CMD, ST and ARG. A controller error alone cannot identify card capacity. |
| 071–074 | Card negotiation or selection. Check the profile and try the tested 16 GB setup on a spare card. |
| 075–079 | FAT32 layout, partition type or root directory. |
| 080 | `DGTSAFE.TXT` blocks launch. Check why it was added. |
| 081–083 | Check for duplicate or malformed app entries and the original 512-byte `DIGIBOOT.DGT` marker. |
| 085–088 | Selected app absent, damaged or inconsistent with its FAT chain. Pads 5–8 are empty by default. |
| 089 | SDHC could not confirm high-capacity mode, or SDSC could not validate the standard-capacity card. Record the displayed response. |
| 090 / 091 | SDSC capacity limit or wrong app. Use the complete paired 1 GB build on an empty spare. |

The loaders only read the card. On SDHC, a valid blank `DGTLOG/BOOT.TXT` can arm a one-shot log. Digitribe writes checkpoints in slots 1–3 after handoff. Slot 0 can stay blank. A failure before handoff can leave the entire log empty. Save a copy before using a fresh 2,048-byte template for another test. The 1 GB build deliberately leaves logging unarmed.

## Static pack 1 verification

* The original 128 × 64 knot and wordmark were compared byte for byte with the SPI display data from both loaders. Tests also checked DIGIBOOT on menu, launch, status and error screens.
* The SDHC app and DSP binaries match the supplied 93a1 rev3 export. The 1 GB app matches the working D4 binary. The SD controller source is unchanged from each corresponding baseline.
* A fresh 16 GB FAT32 test image with the packaged SDHC tree passed all four handoffs, the blank-session check and the PCM startup message check. Additional tests covered the dial, knob, PLAY, timeout, log slots, controller retries, invalid metadata and an unavailable LCD.
* A 960 MiB FAT32 test image exercised the standard-capacity app, DSP transfer, PCM startup message, a project sector and a six-sector session payload. FAT checks and file extraction confirmed the test writes. The 1 GB loader rejected high-capacity responses and a mismatched app.
* Loader trailer CRC-32 values are `D7BEEF66` for SDHC and `1352ECF2` for SDSC. Both loaders are exactly 8,192 bytes. See the archive’s `verification/` directory for the raw simulation results.

The tests cover the included files. Optional kit, take and sample-bank content is separate from the missing A/B session files.
