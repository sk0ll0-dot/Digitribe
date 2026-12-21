Sk0ll0 Tek / Games 01 / E2S experimental
Four games share slot 2. Built on Digitribe 92 Alpha 7 Fix 2.
ARM simulation only. No physical E2S test. Games is silent.

Installation
1. Keep your working card untouched. With power off, use a spare copy of
   your bootable Digitribe FAT32 SD card, 512-byte sectors, 4–64 KiB clusters.
   This requires the existing SD boot setup. No internal update is needed.
2. Copy SD-ROOT/DG2APP.BIN to the card root. Back up any previous slot 2
   app first. Leave DGTAPP.BIN, DGTEXT.BIN and the existing banks alone.
3. Only if TRIBOPET.DAT is absent, copy First-run-only/TRIBOPET.DAT to the
   card root. Replacing it resets the pet. Keep the 1024-byte length intact.
4. The boot menu of this pack (SD-ROOT/KORG/hacktribe/DGTBOOT.BIN) already
   labels pad 2 GAMES. Back up your existing DGTBOOT.BIN before replacing
   it. See README-ALL-rev9.txt at the top of the pack.
5. Eject safely. Boot without USB. Tap and release pad 2 at the selector.
   Pad 1 or timeout boots Digitribe. To switch systems, shut down and reboot.
   If startup fails, power down and go back to your untouched card.

Inside Games
Tap 1–4 to choose. Pad 16 returns to Games. Pad 15 pauses or resumes
arcade play and starts a rematch after game over. Hold power for two seconds.

1  Pulse Rally
   Player 1 uses Level. Player 2 uses Pitch. Turn each knob to set the bat
   height on the court. Edge shots bounce more sharply. Bats shrink during
   long rallies. P1 scores in cyan or green, P2 in magenta or red. First to 7.
2  Flux Drop
   1 left, 2 right, 3 rotate, 4 hard drop, 5 down one row. Dots project the
   landing. Fill nine cells across. Clear multiple rows for a larger bonus.
3  Coil Snake
   1 left, 2 up, 3 down, 4 right. Eat the blinking food and avoid walls
   and your tail. Speed increases every five snacks.
4  Tribogochi
   1 meal, 2 treat, 3 wash, 4 medicine, 5 play, 6 train, 7 toggle Hakken,
   8 sleep or wake. Wake before caring. Treats cost cleanliness. Play and
   training cost rest. The lower right shows age. The egg hatches at age 1
   and grows wings at 12. Hakken kicks, mud, toys and illness occur at random.
   Neglect and illness drain life. After 150 ticks old age can end a life.
   Death persists. Press 13 then 14 to start the next generation.

Time and storage
One tick per minute in Games, including other games and pause. Each later
launch of Games adds one tick regardless of time away. No verified battery
clock. Booting only Digitribe adds no ticks. The first egg starts at zero.
Wait for SAVED before power-off. Actions save after 750 ms of inactivity,
on menu return or on normal shutdown. NO SAVE means volatile play only.
Never pull a live card. Back up TRIBOPET.DAT with the power off.
Two CRC-checked sectors alternate. A damaged latest record can lose the
last change. No protection against card failure or cross-linked files.
Each sector starts with TRIBO1 and eight-digit decimal fields for revision,
age, food, joy, hygiene, rest, life, skill, illness, sleep, death, appearance,
generation and dance. The final four bytes hold CRC32. Avoid text editors.

Verification and source
SHA256SUMS covers the package contents. Its signature uses the included
local public key. Verify its fingerprint independently for authenticity.
The screenshots show emulated LCD pixels in cyan. Hardware timing, controls,
backlight, SD writes and power-off remain unverified. No manufacturer firmware.
Source.zip includes the shared SDK. Use the Games build notes inside.
