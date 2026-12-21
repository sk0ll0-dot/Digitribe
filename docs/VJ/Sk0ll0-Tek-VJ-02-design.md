# Sk0ll0 Tek VJ 02
## Standalone lighting sequencer for the Electribe Sampler

**Design draft 01 · Slot 3 · No VJ 02 firmware released**

The goal is to perform a lighting set with the Electribe, a powered MIDI-to-DMX bridge and fixtures. The Electribe stores the show, runs the sequences and responds to the mixer. A computer is optional for projected visuals.

**What works today** — VJ 01 sends MIDI from the panel. Its desktop companion handles the scenes, audio analysis and Art-Net output. Keep using the VJ 01 instructions with that build. The controls and protocol below are proposed for VJ 02.

## Signal paths

| From | To | Purpose |
|---|---|---|
| Mixer aux or record output | Electribe Audio In | Optional line-level feed for music response |
| External sequencer MIDI OUT | Electribe MIDI IN | Optional clock and transport |
| Electribe MIDI OUT | Powered bridge MIDI IN | Track colors, master, blackout and heartbeat |
| Bridge DMX OUT | Fixtures in a terminated DMX chain | Continuous DMX512 output |
| Optional powered MIDI thru splitter | Computer MIDI interface | Mirror the show for projection |

Use the correct Electribe TRS MIDI adapter. MIDI and DMX use different electrical interfaces and message formats. A passive cable cannot convert them. The VJ 01 Art-Net node alone cannot interpret the proposed MIDI messages. Verify programmable mapping, timeout and blackout behavior before choosing bridge hardware.

## A first show to build

Start with two three-channel RGB fixtures on a dedicated universe. Set their start addresses to 1 and 4. Keep output disarmed during setup.

1. Select internal tempo at 120 BPM. Set both tracks to 16 sixteenth notes.
2. Assign track 1 to the first fixture. Set a deep blue base at 15% brightness. Add 35% accents on steps 1, 5, 9 and 13 with a two-step fade back to base.
3. Assign track 2 to the second fixture. Use amber on steps 3, 7, 11 and 15. Preview the alternating colors on the LCD.
4. Save as **Verse**. Duplicate to **Chorus**, increase the amber level slightly and set a one-bar transition.
5. Check addresses, fixture mode and master level. Arm at low brightness. Queue Chorus halfway through Verse. Expect the change to begin at the next bar and finish one bar later.
6. Press Blackout during the transition. Both fixtures should go dark and stay dark until deliberately rearmed. Restore at low master level.

This walkthrough doubles as the first hardware acceptance test. No audio feed or computer should be needed for it.

## Performance model

A **show** contains the patch, scenes and tempo settings. A **scene** stores all 16 tracks, including their steps, colors, fades and modulation. A **track** controls a fixture or a group. Multiple fixtures can share a track. The first release rejects overlapping channel ranges and competing track assignments.

Each track has 1–128 steps. At sixteenth-note resolution in 4/4, 16 steps make one bar and 128 make eight. Each track loops independently. An empty step holds the base look unless a previous fade is still running. A step accent sets a target brightness and optional color override, then returns to base over its programmed fade.

Scene changes default to the next bar. Start incoming tracks on step 1 and blend from the current output to their evolving values. A new request replaces the queued scene. If a transition is already running, start the next blend from the actual displayed levels. Apply master brightness after blending. Blackout overrides all levels and cancels queued recalls.

### Proposed panel layout

| Control | Action |
|---|---|
| Part mode + pads 1–16 | Select a lighting track |
| Step mode + pads 1–16 | Toggle steps on the current page |
| Page controls | Select one of eight pages |
| Scene mode + pads 1–16 | Queue a scene |
| Hold a step and turn knobs | Edit the selected step |
| Level / Pitch / Resonance | Master brightness, hue and saturation |
| Mod Speed / Mod Depth | Chase rate and amount |
| Attack / Decay / EG | Fade in, fade out and audio sensitivity |
| Play / Stop | Run or stop the sequencer. Stop fades to black |
| Dedicated physical shortcut, to be verified | Immediate latched blackout in every mode |

Reserve an always-accessible button for blackout before enabling live output. Pad 16 alone conflicts with step 16. Verify simultaneous events, held pads and menu behavior on hardware. The LCD must distinguish preview, armed, blackout and clock loss. A one-way MIDI link can show commands sent but cannot confirm fixture state.

## Music response

Start with manual tempo and tap tempo. Add MIDI clock at 24 pulses per quarter note, six clocks per sixteenth. Start resets position, Continue resumes, Stop fades to black. On external clock loss, stop advancing, fade to black and require a deliberate restart.

Audio response is a separate modulation layer. First prove that the slot can read Audio In. Measure silence, clipping and delay with a known line-level signal. Analyze bass, mid and high energy on the DSP, sending only smoothed levels and transient flags to the sequencer.

- Route bass attacks to bounded brightness accents.
- Route midrange energy to a small hue offset.
- Route high-frequency energy to chase depth.
- Use a noise gate and separate attack and release. On silence return smoothly to the programmed look.

Band energy cannot reliably isolate a kick or hi-hat from a complete mix. Keep musical timing on the selected clock. Automatic tempo detection comes later if live measurements justify it.

## Bridge protocol proposal 0.1

Use a dedicated MIDI link. The bridge stores a fixture-address table and continuously refreshes one DMX universe. Begin with contiguous RGB triplets only. Match the bridge patch to the show manually until patch transfer exists.

| MIDI message | Bridge behavior |
|---|---|
| Channels 1–16, CC 20 / 21 / 22 | Stage red, green and blue for the corresponding track, each 0–127 |
| Channel 16, CC 23 | Commit all staged tracks together at the next DMX frame |
| Channel 16, CC 24 | Set master brightness, 0–127 |
| Channel 16, CC 55 value 127 | Immediately latch blackout, independent of commit |
| Channel 16, CC 119 value 1 | Heartbeat every 250 ms |

Use a physical bridge arm control for the first prototype. Require a fresh heartbeat, a complete initial frame and zero master before arming. On timeout of one second, latch blackout and discard pending updates. Heartbeat recovery never rearms. Reset to disarmed on power-up. Do not mix the VJ 01 mapping with this protocol.

For each color component, output round(255 × component × master / 127²). A 16-track refresh needs 48 color CCs, one commit and one master. At 15 refreshes per second that is 2,250 bytes/s before heartbeat, about 72% of the 3,125 bytes/s MIDI wire budget. A full update takes 48 ms. Prioritize blackout ahead of queued color changes. Measure latency before increasing refresh rate. The bridge interpolates fades between updates and must bypass smoothing on blackout.

Use a dedicated test universe. Configure fixture signal-loss behavior and provide an independent physical cutoff. A software command cannot guarantee darkness if the bridge freezes or the cable fails. Exclude strobe, laser, fog, movement and fixture reset channels from the RGB prototype.

## Development order and release gates

| Milestone | Work | Evidence required |
|---|---|---|
| 1 · Bench | One RGB track, internal clock, master, blackout, simulated bridge | Verify exact output bytes, power-up dark, unplug timeout and no automatic rearm |
| 2 · Sequencer | 16 tracks, 128 steps, independent lengths, scene fades, MIDI sync | Run the Verse and Chorus example, test 7 against 16 steps, clock loss and blackout under full load |
| 3 · Storage | Dedicated show file on SD with two checksummed generations | Recover the last valid show after an interrupted save. Never overwrite Digitribe or Games data |
| 4 · Audio | Slot-specific DSP loading, input meter, three bands and transient response | Test silence, test tones, full mixes and clipping. Compare timing with audio disabled |
| 5 · Stage | Physical bridge and fixtures, optional visual mirror | Perform a complete set without a computer. Disconnect the projection computer without affecting lights |

Keep moving heads and XY pan/tilt for a later fixture-profile release. Verify travel limits and channel assignments for each model before enabling motion.

### Source notes for the next build

- VJ 01 uses slot 3, DG3APP.BIN. Preserve slots 1 and 2. Keep the existing desktop companion available for VJ 01.
- cpu/src/apps/monosynth/vj.h contains the current panel callbacks, channel 16 CC output and heartbeat. Its pad messages need a separate mapping from VJ 02.
- cpu/groove.c already defines 16 parts with 128 steps each. Reuse its timing ideas and independent indexing. Store lighting data separately from musical patterns.
- cpu/src/apps/monosynth/clock_cc.h contains internal and external clock routing code to evaluate.
- cpu/src/kernel/service/svc_dsp.c currently returns immediately from _dsp_boot in the VJ build. Verify the DSP image path, input routing and memory budget before promising onboard analysis. Do not replace slot 1 audio files.

**Next deliverable** — A slot 3 bench build and matching bridge simulator that can run the first blue accent sequence with no desktop sequencer. Physical bridge selection and the blackout button assignment remain open.
