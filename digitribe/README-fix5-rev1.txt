Digitribe 92 Alpha 7 - fix5 (safe save-file creation) - rev1
Sk0ll0 Tek - sk0ll0tek@gmail.com

Same as fix4 (no zipper noise, makes its own save file), with fixes from a
code review of the save-file creator:

- FIXED (critical): swapping the card while the warning was on screen could
  zero sectors of other files and leave a broken DT128S.DGT. The file size
  is now worked out from the card that is actually in the slot.
- FIXED: creating is refused while playing, recording or updating over USB
  ("Stop first").
- FIXED: the screen shows "Creating, wait" (header "busy") before the work
  starts, so the unit does not look frozen.
- FIXED: a folder or volume label named DT128S.DGT is no longer treated as
  missing; nothing is written.
- Screen shows "build 92a7f5".

INSTALL
- Card: SD-ROOT/DGTAPP.BIN and SD-ROOT/DGTEXT.BIN to the card root.
- USB: UPDATE/Digitribe92a7-fix5-UPDATE-Pulse10-rev1.dgt with
  Studio-Audio-92a7-fix5-rev1.html (accepts fix2 to fix5).

TESTED (simulation only, NOT yet on hardware)
- Real app code in the ARM emulator on FAT32 card images, checked with
  fsck.fat: create + save, 9 power-cut points, full card, card swapped on
  the warning (both directions, other files byte-identical), folder named
  DT128S.DGT, refused while playing, busy screen drawn before any write.
- All earlier emulator tests and DSP checks pass.
- App 130512 of 130560 bytes.
