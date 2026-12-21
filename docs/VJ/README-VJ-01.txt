Sk0ll0 Tek VJ 01 • Experimental E2S MIDI controller + desktop visualizer

Preview
Open VJ.html in desktop Chrome or Edge. Try the pads and sliders. Project
fullscreen on a second display and press Esc to return. Space blacks out.
Choose Connect audio and allow the computer microphone or line input.
For a mixer feed use a suitable audio interface as the default browser input.
Bass modulates brightness, mids shift color and highs thicken the graphics.
Audio stays local. The Electribe audio jack and USB are unused in this build.

Electribe
Use a spare copy of a working Digitribe boot card with Boot Menu 01.
Power down. Back up slot 3 if occupied. Copy SD-ROOT/DG3APP.BIN to the
card root. The boot menu of this pack (SD-ROOT/KORG/hacktribe) already
labels pad 3 VJ. See README-ALL-rev9.txt at the top of the pack.
Keep your original Digitribe files and boot markers. Safely eject.
Tap pad 3 in the boot menu. The instrument now runs VJ instead of Digitribe.
Reboot with pad 1 to return. Hold power for two seconds to shut down.
Connect MIDI OUT via the correct Electribe TRS MIDI adapter to a computer
MIDI interface IN. Click Connect MIDI, choose that input and press pad 15.
The LCD shows outgoing actions only. Check actual settings on the computer.

MIDI channel 16
CC20–27 in order use Level, Pitch, Resonance, Mod Speed, Mod Depth,
Attack, Decay and EG for master, hue, saturation, speed, audio gain, fade,
depth and zoom. Values are absolute. Fade smooths brightness and hue.
Pads 1–16 send CC40–55 at 127. CC119 is the heartbeat every 250 ms.
1–8 recall looks. Adjust sliders, click Store next look and tap a destination.
9–12 select four motion and light patterns. 13 taps tempo. 14 toggles audio
response after permission. 15 freezes or resumes motion and leaves blackout.
16 blacks out and disarms. Re-arm separately. Save show writes eight stored
looks, motion mode, tempo and patch to this browser origin. Load starts dark.
Store changes to a look before saving. Use the same URL for recall.

Lights
MIDI and DMX512 use different electrical signals and data formats.
Use a dedicated lighting network and an Art-Net to DMX node. Never connect
MIDI directly to DMX. Patch only consecutive three-channel RGB fixtures
in the selected color order. No dimmer, pan, tilt, strobe or laser profiles.
The bridge owns the entire universe and sends zero on unused channels and
while disarmed, including at startup. Never share it with another controller.
Set the node to black out on signal loss. Keep a physical cutoff available.
A software blackout cannot guarantee darkness after a cable or power failure.

From this directory run Python 3.10+ with the node IPv4 and zero-based
Art-Net port address. Example for a node at 192.168.1.50 on universe 0
  python3 bridge.py 192.168.1.50 0
On Windows use py instead of python3. Use the page it opens on localhost.
Allow local UDP 6454 on the lighting network. Select start address 1–510,
fixture count 1–170 and channel order. Start low with one RGB fixture.
Click Arm output. This sends 25 frames/s. The status shows transmission
intent only. There is no node acknowledgement. Keep the tab visible.
If MIDI was selected, loss of heartbeat disarms after 1.1 seconds. Missing
browser frames cause the running bridge to send zero after 0.7 seconds.
Black out before Ctrl+C. Moving patterns and rapid changes may affect
photosensitive viewers. Avoid high brightness or fast changes.

Tests
ARM emulation covered boot, knobs, pads and heartbeat. Chromium tests
covered synthetic bass, MIDI input, storage, UDP loopback and blackout.
No physical hardware test. check.py is an optional developer test, requiring
Playwright and Chromium on Linux. No dependency installs for normal use.
