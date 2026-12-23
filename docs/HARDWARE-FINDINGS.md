# E2/E2S hardware findings

[Back to the README](../README.md)

Research notes written while building Digitribe, kept apart from the released firmware so anyone
in the scene can read, check or build on them without touching Digitribe's own code. Labels follow
the usual convention: **HW** = seen on a real unit, **CODE** = read from running open-source firmware
(Freetribe/Digitribe/boot menu), **DEC** = from public decompilation work, **DS**/**UNV** = datasheet
or recalled, not independently confirmed. Full detail, citations and raw probe logs are in the
`e2-hardware-research` repository; this file is the short version for people who just want the facts.

No KORG firmware, `SYSTEM.VSB`, or Hacktribe binary patch is included here, in that repository, or in
any Digitribe release. Addresses, offsets and behaviour only.

## Chips and clocks (HW unless noted)
- Main CPU: TI AM1802, ARM926EJ-S r0p5, 16 KB I-cache + 16 KB D-cache (32-byte lines), MMU.
- DSP: Analog Devices Blackfin, BF523 per the Hacktribe wiki, BF527 per Digitribe's own docs and the
  `-D__ADSPBF523__` build flag actually used — this conflict is still open.
- OSCIN 24 MHz; ARM core 300 MHz; peripheral/SD clock (SYSCLK2) 150 MHz; DDR2 150 MHz, 16-bit, 64 MB,
  with the window aliasing above 64 MB (no fault).
- Boot ROM identifies itself as `d800k008`, dated 2011-01-14.

## Memory and performance (HW)
- Boot-menu apps start with the MMU and both caches off. Running uncached costs roughly 5–9x versus
  I-cache on: any app that skips enabling caches is leaving most of the CPU on the table.
- Moving the MMU page table to DDR, and running cold code from DDR, both work on real hardware with no
  measurable correctness cost (about 20% slower than on-chip RAM with I-cache on, versus 2x slower with
  caches off entirely). This frees roughly 16 KB of on-chip RAM that every released Digitribe app has had
  to spend on the page table.
- On-chip RAM: ~221 MB/s read uncached, ~579 MB/s cached. DDR: ~122 MB/s CPU read (latency-bound, cache
  doesn't help a one-shot stream), ~500–560 MB/s CPU write, but only ~66 MB/s CPU-driven DDR→DDR copy.
  EDMA moves DDR→DDR at ~216 MB/s, over 3x the CPU copy rate: any bulk move (samples, framebuffer, DSP
  overlay) belongs on EDMA, not a CPU loop.

## DSP memory budget (static measurement of shipped Digitribe 92 fix5 images)
- L1 **data** is the real wall: 98.8% and 99.2% full in the two banks. L1 **code** is not: about 14.5 KB
  free across both banks. Any new voice or effect should spend data memory carefully (sample pools, delay
  lines, tables) before worrying about code space.
- Upstream Freetribe's DSP linker script maps 64 KB of contiguous L1 code that does not exist on this
  part (0xFFA0C000–0xFFA0FFFF is unmapped); a module that uses the top of that range links cleanly and
  then fails to boot. Digitribe's own linker script already corrects this; upstream Freetribe does not.
- The ARM app slot (130,560 bytes) was effectively full before the MMU-in-DDR change above: 48 bytes
  free in the shipped 92 fix5 build.

## SD card (HW)
- KORG's own driver uses a 1-bit bus, PIO, CLKRT 7 (9.4 MHz). Measured on a real card: CMD18
  (multi-block) reaches 97–98% of the raw 1-bit bus rate at every clock tried, up to 2.95 MB/s at 25 MHz.
  CMD17 (single-block) costs about 0.42 ms of extra per-command overhead and should not be used for bulk
  loads.
- 4-bit and high-speed mode are wired (the pins are muxed) and the test card reports high-speed support,
  but neither has been exercised on hardware yet — the first probe attempt had a bug in its own 8-byte
  SCR read, not a card fault.

## ARM↔DSP link beyond the existing SPI1 control channel (HW on the ARM side, DSP side UNV)
- KORG's own firmware configures EMIFA chip-select 2 as a 16-bit async port (~40 MB/s raw) wired to the
  pins the Blackfin's Host DMA Port expects, and the port reads back as already live (status bits set)
  at boot. This looks like a real, factory-used ARM↔DSP data path separate from the SPI1 control link,
  but the Blackfin-side register state has not yet been read to confirm it.
- Several other peripherals are powered but sit idle in the factory state: McASP0 (audio serial port),
  UART2. Both are plausible second audio or debug paths, neither traced further.

## Flash-free code execution research
A natural question for anyone doing this kind of work is whether unsigned code can run on an unmodified
unit without writing to flash at all. The honest answer, from a static read of the real
`electribe_sampler_system_v202.zip` firmware image (ARM, little-endian, loaded at 0xC0000000): the sample
file loader we were able to locate does carry an explicit bounds check before it advances through
chunked file data, with a defined error path — not the unchecked read the very first pass (based only on
a companion host-side Python script, not the firmware itself) had speculated. No file-parsing bug was
found. This was one function out of a large and only partly mapped firmware image; it rules out the
easy version of the idea, not the whole surface, and no further work in this direction is planned.

## What's still open
- DSP part number (BF523 vs BF527) and its real clock, which bounds the per-sample cycle budget.
- Whether the Blackfin has its own external SDRAM fitted, which would open a second route to more DSP
  data memory besides the EMIFA/host-port path above.
- 4-bit/high-speed SD on real hardware.
- The ARM-side host-port write path and the Blackfin-side register state.

Raw probe logs, full citations and the test programs that produced the numbers above are kept in the
`e2-hardware-research` repository, alongside the AGPL firmware this applies to.
