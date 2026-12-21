# Digitribe 93a1 · DIGIBOOT

**Sk0ll0 Tek** · KORG Electribe 2 · Static SD pack 1

**A 16 GB card was tested and works on the Electribe 2 Synth (E2).** For that setup, use the SDHC folder. A separate build brings Digitribe to a 1 GB standard SD card. Both include the two session files missing from the 93a1 rev3 export.

![DIGIBOOT LCD captures showing the original knot, the SDHC menu and the 1 GB launch screen](DIGIBOOT.png)

The screens above come from the rebuilt loaders running in an ARM emulator. The hardware reports cover the working card setups before this screen update. See [test results and SD findings](FINDINGS.md).

## Choose one folder

| Card | Folder inside `Digitribe93a1-STATIC-1.zip` | Startup |
|---|---|---|
| 4–32 GB SDHC, including the tested 16 GB setup | `01-SDHC/SD-ROOT/` | Knot → DIGIBOOT → select an app |
| 1 GB SDSC, standard capacity | `02-SDSC-1GB/SD-ROOT/` | Knot → DIGIBOOT → Digitribe starts automatically |

Keep each loader with its own app. The 1 GB version uses different SD addressing for reads and saves. **Do not combine the two folders.** For a new card, the tested 16 GB setup is the first choice. Physical 64 GB and 128 GB SDXC support remains unconfirmed.

## Before you start

Digitribe runs from SD on Electribe 2 Synth (E2) and Sampler (E2S) systems configured for compatible dual boot. This pack assumes the instrument already loads `KORG/hacktribe/DGTBOOT.BIN`. It contains no internal firmware update, KORG firmware or `SYSTEM.VSB`.

For first-time setup, see [Digitribe Studio 2.5 rev5](https://github.com/sk0ll0-dot/Digitribe/tree/main/studio) and its [manual](https://github.com/sk0ll0-dot/Digitribe/blob/main/studio/Studio-Manual.pdf). Choose the correct model in Dual boot and keep the restore backup. Older repository card folders and USB updaters belong to their own releases.

## Already have a working 93a1 card?

1. Back up the entire card to your computer. Work on a spare copy and leave the original intact.
2. **To fix “SD unavailable” only**, copy any missing `DTRIBE_A.DGT` and `DTRIBE_B.DGT` from `ADD-IF-MISSING/` to the card root. Skip every file already present. A newly initialized session can say **SD empty**.
3. **To get the knot and DIGIBOOT screens**, replace only `KORG/hacktribe/DGTBOOT.BIN` from the matching folder on an existing 93a1 SDHC or 1 GB D4 installation. Keep your apps, saves and marker. The 1 GB card must already have the paired D4 app.
4. Safely eject and insert the card while the Electribe is off. Power on and wait for the knot and DIGIBOOT.

**Never copy a full SD-ROOT over a working card.** The blank session, pattern, project and app data files can overwrite your work. Preserve existing files even if they look damaged.

## Set up an empty spare card

1. Back up the card. Formatting erases its contents. Use one FAT32 volume with 512-byte sectors. Use 4 KiB clusters on the 1 GB card. The 16 GB image tests used 16 KiB clusters. For a partitioned card use the first MBR partition, type `0B` or `0C`. Avoid GPT, exFAT and FAT16.
2. Extract the archive on your computer. Copy **the contents of one SD-ROOT folder** to the empty card. Check that `KORG/`, `DIGIBOOT.DGT`, `DGTAPP.BIN`, `DGTEXT.BIN` and both session files are at the top level.
3. Safely eject, insert with power off, disconnect USB for the first test and power on. On SDHC, wait for the menu before pressing a pad.
4. Check audio. Use a disposable project in a free slot to test saving. Wait for writes to finish, shut down normally, restart and reload the project before relying on the card.

## DIGIBOOT controls

| Pad | SDHC app |
|---|---|
| 1 | Digitribe 93a1 |
| 2 | Games |
| 3 | VJ01 |
| 4 | Touch FX |
| 5–8 | Reserved for additional apps. Empty slots show STOP 085. |

A pad launches immediately. Use a knob or the dial to select, then press PLAY. Four seconds of inactivity launches the highlighted app, initially Digitribe. On 1 GB SDSC, only Digitribe has the adapted storage driver. The launch screen runs automatically.

## Recovery

If startup stops, photograph the whole display, including any STOP number and command rows. Let any active write finish before powering down. Try the original working card. On a configured dual-boot system, starting without the card returns to Hacktribe.

To undo the screen update, restore the saved `DGTBOOT.BIN`. The archive also includes the previous `rollback/SDHC-D3.BIN` and `rollback/SDSC-D4.BIN`. Use only the corresponding one, renamed to `KORG/hacktribe/DGTBOOT.BIN` on a copy of the matching setup. These files restore only the loader.

[SD findings and STOP codes](FINDINGS.md) · [Recovery guide](https://github.com/sk0ll0-dot/Digitribe/blob/main/docs/Digitribe-Debrick-91r2-rev1.txt) · [App development](https://github.com/sk0ll0-dot/Digitribe/blob/main/docs/HOW-TO-CODE-A-BOOT-APP-rev2.txt)

## Credits and source

Digitribe, the knot artwork and Digitribe Studio by **Sk0ll0 Tek**. Built on the work of **bangcorrupt** and the Freetribe contributors. Runs with [Hacktribe 2](https://github.com/bangcorrupt/hacktribe).

The static archive includes loader sources, the 1 GB storage changes, rebuild instructions in `source/BUILD.md`, test logs and `SHA256SUMS.txt`. The 93a1 base application came from the rev3 binary export. Its full source is absent from this pack.

[AGPL-3.0-or-later](LICENSE) · [Font licence](FONT-LICENSE.txt)
