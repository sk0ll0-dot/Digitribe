# Rebuilding Static 1

From the extracted archive root, run `sh source/rebuild.sh` for a byte comparison or `sh source/rebuild.sh test` to include the ARM and FAT32 simulations. The script creates a fresh temporary working directory, prints its path and leaves the results there. No SD card, network access or device privileges are required.

The reference tools were GNU Arm Embedded GCC 12.2.1, binutils 2.40 and Python 3. Tests use Unicorn 2.1.4, Pillow, dosfstools 4.2, mtools, truncate and GNU cp. Use a filesystem that supports sparse files for the 16 GB and 960 MiB images. Run Python with assertions enabled. To reproduce the preview, run `python3 preview.py` from the temporary directory after testing, with DejaVu Sans Mono Bold installed.

## Inputs and changes

* Loader baseline is Sk0ll0 Tek’s BootMenu rev6 in sk0ll0-dot/Digitribe, commit `5573c0b55106111fbd60ac4a0dc1673c5ae923c6`. The two trees keep separate D3 and D4 controller implementations. `hc/` is the high-capacity menu. `sc/` is the single-app SDSC build.
* The input app in the SDHC tree is the supplied 93a1 rev3 file. Its SHA-256 is `bb11b3108467c89e07c6db4b5ff73d2135719e4540cf823d1850362dc1cfe8e5`. The script copies this to the temporary SDSC build's `Original/` folder. The SDSC app SHA-256 is `7aad2683d35c647cd8e6738fabf0e0580fba8c6f295549c45f4e87a69127a256`.
* The 1 GB application uses a compiled storage adaptation applied to the exact input image by `sc/port.py`. The program checks the input digest, header, CRC and call sites. Do not reuse the offsets on another version. The 93a1 application and DSP source is in `source/Digitribe93a1-firmware-source.zip` at the repository root; it rebuilds the SDHC `DGTAPP.BIN` and `DGTEXT.BIN` byte for byte (see that zip's BUILD.md for the exact toolchain and SHA-256 values).
* Both loaders embed the 1,024-byte artwork from app file offset 92,316. `knot.py` checks the digest and omits only blank margins on each LCD page. `splash.h` restores the pixels at their original positions without reading the card. `check_lcd.py` validates captured frames.
* To fit the 8 KiB SDHC loader, the orchestration code uses Thumb with ARM-only instructions in `start.S`. It shares the CRC routine and MIDI packet writer. The relocated handoff runs in ARM mode. The CPU control checks, write drain, readback and app CRC verification remain enabled. The splash uses a bounded wait and the four-second menu timer restarts afterward. SDSC retains direct launch with bounded delays and no new panel or timer setup.
* Each linker script reserves the trailer. The final eight bytes contain DGB1 and a little-endian CRC-32 over the first 8,188 bytes. Host rebuilds compare the complete files with the shipped binaries. Compiler changes may alter code size or output.

The test logs in `verification/` describe modeled peripherals and FAT images. Use `sha256sum -c SHA256SUMS.txt` from the extracted archive root to check all shipped files before use. Save files and logs can change during normal operation.
