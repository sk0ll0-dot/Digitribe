Sk0ll0 Tek | Digitribe 92 save files | rev1

"Card not ready" when you save = Digitribe cannot find its save file.
Digitribe never creates files on the card. It only writes inside files
that are already there:
  DT128S.DGT   16 save slots      (4,259,840 bytes, empty)
  DT128P.DGT   patterns           (4,325,888 bytes, empty)

The program-only packs (the fix2 SD test zip, the E2S apps packs) do not
contain them, so a card set up only from those cannot save.

CHECK FIRST: look at the card root.
  The files are there  ->  do NOT copy these. Copying again ERASES every
                           save on the card. Send a photo of the bottom
                           line of the Save page instead.
  The files are missing ->  copy both from CARD-ONCE to the card root.

Each file must sit on the card in one piece. Copied onto a card with
free space, it normally does. If the Save page says "DT128S fragmented":
copy everything off the card, format it FAT32, copy everything back.
Then open the Save page: it should say "Pick a slot to save".

Same blank files as CARD-ONCE in the Digitribe 92a7 fix2 update pack.
