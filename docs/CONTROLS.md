# Animate control map

This guide covers one Animate instrument with a ten-lane sequencer. The controls
are connected to the shared audio runtime. The owner reports the latest installed
build works well with no further audio-processing issues so far (2026-11-30).
Detailed acceptance of every control and patch-storage workflow is not recorded.
The simulator was rebuilt with the slot-LFO addition on 2026-12-04; that addition
has not yet been accepted on hardware.

## Startup and screen layout

Power-on shows the TLBX-1 splash for about 1.6 seconds while the pads sweep. Keys
already play during it; any button or encoder skips straight to Home. Every
screen's header shows the view on the left, then the lane (orange), slot (purple)
and step page; `*` marks unsaved edits. Parameter and mixer rows show their
value on the right with a position bar underneath. Bipolar controls such as
coarse/fine tuning and pan fill from a centre mark.

## Home and sound patches

The firmware starts on Home after the splash. **Shift + GLOBE** returns Home. Its header identifies
the selected slot; Home shows the loaded sound, Hold/arp status and an unsaved-edit
indicator. Pads 1–4 open slots A–D, 5/6 open X/Y modulation, 7 opens Mixer and 8
opens Sequencer. Pads 9, 10, 11, 12 and 13 open Patches, Global, Masks, Routing and
Effects; Pad 15 requests Save and Pad 16 opens the visualizer.

**PATCH** opens the sound browser without changing the sound. Left/right or K1
browses the sixteen patches in the selected bank. **Pad 4 opens Banks**:
Pads 1–4 select Factory 1–4; Pads 9–12 select User 1–4. Unassigned pads are
inactive. PATCH, Left or PARA return from Banks without changing the sound or
selected patch. The selected
bank's LED flashes; its patches appear after selection.
Factory 1 preserves the original first sixteen sounds. Factory 2 is Industrial,
Factory 3 Ambient, and Factory 4 Techno/Trance, with sixteen 128-step compositions
each. The six displaced original compositions remain downloadable from the
simulator's archive link, ready to restore using Import project.
Pad 1 (or PATCH again) requests Load; Pad 2 returns Home; Pad 3 requests Save.
**Shift + PATCH** also requests Save. From a factory bank, Save opens the
user-bank picker first: select Pad 9–12, browse the destination with K1/arrows,
then press Pad 3 to save. Factory banks cannot be overwritten. Existing User
01–16 saves remain in User Bank 1; there are now sixty-four user destinations.
In either confirmation screen, **Pad 1 or PARA confirms**, and **Pad 2 or Left
cancels**. Loading replaces the sound; saving replaces the selected user slot.

A sound patch includes all four slots, the bank wave held by each wave register,
their rendering modes, vector modulation, effects and musical settings. It does
**not** save the sequence or its step locks; loading a sound leaves those intact.
The factory sounds with sequences are the exception: their confirmation
reads LOAD SOUND + SEQ, and loading one replaces all ten lanes (steps and locks)
and sets tempo, length and division. Transport keeps playing or stays stopped.
Patches saved before the wave bank load with the original four waves. Browser project export remains the full
session backup. Browser user patches live in this site's local browser storage,
separate from hardware flash. Keep the same browser/profile and simulator address;
clearing site data removes those browser patches. Use project export for a portable
backup. A failed save leaves the unsaved indicator set.
Hardware storage initialization and its backup procedure are covered in INSTALL.md.
Device audio pauses during flash writes; saving is not a seamless live-performance
operation. Patch loading preserves the sequence but releases the previous voices.

## Direct sound navigation

In the simulator, use the visible **Slot A**, **Slot B**, **Slot C**, **Slot D**,
**X Mod** and **Y Mod** buttons above the hardware panel. One click opens the
chosen controls; the active button stays highlighted.

On the hardware, press **PARA** to enter sound parameters:

- Pads 1–4 select A–D.
- Pad 5 opens X modulation; Pad 6 opens Y modulation.
- The same six pads work from the modulation views. On the new SLOT LFO page,
  pads 1–4 change the selected slot while keeping its LFO page open; PARA returns
  to sound parameters. They also work from the randomization-mask view.
- **Shift + PARA** opens X modulation directly from any view. Existing
  **Shift + Pad 8** also opens X modulation; arrows reach Y, slot WT LFO and SLOT LFO.

Startup loads different wavetables into A–D with identical volume and other slot
settings. Navigation does not reset or randomize those settings. Named factory
presets, saved sessions and deliberate edits may have different slot settings.

## Mixer: Shift + Pad 4

The eight knobs always address the four sound slots in alternating volume/pan
pairs. Selecting a different lane, slot or fader bank does not change this order.

| Knob | Sound control |
| --- | --- |
| K1 | Slot A volume |
| K2 | Slot A pan |
| K3 | Slot B volume |
| K4 | Slot B pan |
| K5 | Slot C volume |
| K6 | Slot C pan |
| K7 | Slot D volume |
| K8 | Slot D pan |

The faders retain sequencing-lane levels. Left/right selects lanes 1–4, 5–8 or
9–10 for those faders; the last bank has two active faders. Pads 1–4 toggle the
corresponding lane mutes in that bank. These lane controls are separate from the
four sound slots. The screen identifies the current fader lanes below the eight
slot controls.

## Sound parameters: PARA or Shift + Pad 3

Pads 1–4 select slots A–D. Left/right switches between two knob banks. Faders
1–4 control the selected slot's Attack, Decay, Sustain and Release.

Release uses a cubic fader curve for finer short tails: approximately 0.16 s at
25% travel, 1.25 s at 50%, 4.22 s at 75%, and 10 s at maximum. Attack, Decay
and Sustain retain their existing mappings. Saved release values stay in
seconds and are not remapped. These are full-level release durations; releasing
from a lower envelope level shortens the linear fade. FX tails are separate.

| Knob | Bank 1 | Bank 2 |
| --- | --- | --- |
| K1 | Wave (bank browser) | Wavetable LFO sync |
| K2 | Coarse tuning | Wavetable LFO division |
| K3 | Fine tuning | Sample start |
| K4 | Volume | Loop start |
| K5 | Pan | Loop end |
| K6 | Wavetable LFO amount | Filter type |
| K7 | Wavetable LFO shape | Filter cutoff |
| K8 | Wavetable LFO rate | Filter resonance |

Shift + Pad 5 cycles the selected slot and opens its parameter/envelope view.
Changing the editing slot does not replace its sound or reset its values.

## Sequencing and modulation

- Shift + Pad 1 opens lane selection; pads 1–10 select the editing lane.
- Shift + Pad 2 opens the sequencer. Pads toggle the displayed sixteen steps;
  left/right selects one of eight pages. Hold a step pad and use K1–K4 to edit
  note, velocity, gate and probability. Editing does not require stopping playback.
- Shift + Pad 6 opens per-slot randomization masks; pads 1–4 select the slot and
  left/right switches mask banks.
- Shift + Pad 7 opens randomization routing. Left/right changes the step page;
  Shift + left/right switches routing control banks. Shift + Arp applies the
  selected randomization operation.
- Shift + Pad 8 opens X modulation; left/right cycles Vector X, Vector Y,
  the selected slot's wavetable-position LFO and its targetable SLOT LFO.
- Shift + Pad 16 opens the visualizer; left/right switches its view.
- Shift + Note Repeat toggles Hold. Shift + Chord toggles wheel-to-XY routing.
- GLOBE opens global pages; left/right switches pages and GLOBE returns to the
  previous view.

The intended sound reference is the earlier Melodee Animate adaptation. New
parameter access must preserve untouched preset sound. The four source choices
are its original wavetable assets; arbitrary sample import is not implemented.

## Targetable LFO per slot

Press **Shift + PARA, then Left once** for SLOT LFO. Pads **1–4** select A–D
without leaving this page. Each slot has its own independent LFO in addition to
the existing wavetable-position LFO. PARA returns to that slot's sound controls.

| Knob | Control |
| --- | --- |
| K1 | Target: any of the twenty logical slot parameters |
| K2 | Sine, triangle, square, saw or sample-and-hold |
| K3 | Rate, 0–20 Hz: 0.1 Hz per step; hold Shift for 0.01 Hz (used when Sync is off) |
| K4 | Depth, 0–1; zero disables modulation |
| K5 | Tempo sync on/off |
| K6 | Division: 1/16, 1/8, 1/4, 1/3, 1/2, 1, 2 or 4 bars |
| K7 | Phase offset, 0–1 cycle |
| K8 | Inactive |

For autopan, select PAN with K1 and raise K4; K3 changes its speed. Repeat for
each slot, using different rates or phases for independent stereo movement.
Depth 1 moves by up to half the target's full range on either side of its base
value, clamped at the limits. Thus centred pan can sweep fully left/right.
The base knob and step-lock values are retained; modulation is applied to the
effective voice values. Discrete targets switch in steps, not crossfades.
SOURCE REG switches among the four waves already loaded into RAM, as requested;
it does not load entries from the 289-wave bank while rendering.

The LFO runs once per 32-sample control block and is shared by all notes playing
that slot. It is free-running, not retriggered by each key; depth zero freezes
its phase. Preset/patch loading resets its running phase. Attack/decay/release
targets affect the corresponding envelope stage rather than retriggering it.
WT sync/division targets follow the existing position-LFO settings. In VOICE
filter mode only slot A's filter targets affect sound, as explained below.

New and older patches start with depth zero. Sound-patch and browser-project
format 6 preserves all four LFO configurations, limiter choice and both devices.
Formats 1–5 remain loadable. Older firmware cannot read newly saved format-6
files. Automatic voice shedding remains disabled. Modulating
coefficient-heavy targets such as filters costs more than pan/level; hardware
headroom at the owner's chosen polyphony remains to be measured.

## Devices

Press FX to return to the original effects. Left and Right cycle between
Effects, G8, Granulator and Grain Bus. Device edits are live during playback.

| Page | Controls |
|---|---|
| GLOBE → Audio | K8 grain budget (8, 12, 16 or 24, default 12) |
| G8 (Shift + FX) | K1 enable, K2 gate steps per sixteenth (1, 2, 4, 8, 16), K3 smoothing (0–100 ms), K4 select step, K5 amplitude (0–15), K6 page, K7 PRE/POST FX |
| G8 pads | Toggle the selected page’s 16 steps. Shift + arrows also changes page. K4 selects a step without toggling it. |
| Granulator | K1 enable, K2 dry/wet, K3 rate (1–64 Hz), K4 size (8–450 ms), K5 pitch (±36 semitones), K6 contour, K7 spray, K8 freeze |
| Grain Bus | K1 timing jitter, K2 size variation, K3 stereo width, K4 feedback, K5 read position (0 is newest), K6 reverse |

Animate captures about 372 ms of the combined slot signal in mono and returns stereo grains.
Freeze holds that buffer. When recalled on an empty buffer, it captures the
first loop of new sound. Bypassing the Granulator clears the capture.
Full wet keeps feeding the buffer. Reducing the budget lets active grains finish.
G8 gates the blend before FX in PRE, or the complete mix in POST. Delay
and reverb continue internally while POST is closed. Both devices start
bypassed on older sounds. Device settings apply to the whole instrument. The grain budget is global.

Audio K8 replaces the RANDOM LEFT readout. Browser projects include the
grain budget. Patches leave it unchanged. Neither stores captured audio.

## Global output

On **GLOBE → Audio**, K1 controls MASTER and **K3 selects LIMITER On/Off**.
K4's **LIMIT RED %** is a read-only, instantaneous gain-reduction percentage:
zero means no limiting; 50 means the limiter is halving the combined amplitude.
These replace the fixed PCM BITS/SYNTH HZ readouts; audio stays 16-bit/44.1 kHz.
The stereo-linked limiter affects the whole mix, so sustained slots can duck
other slots when enabled. Off bypasses that envelope-controlled gain reduction;
the final soft clipper remains and can still saturate an excessively hot mix.

Output is fixed 6 dB lower than the preceding build (12 dB below the original
donor mix), before limiting, at every MASTER setting. Bypass does not undo that
attenuation. Limiter starts On and its choice saves with sound patches/browser
projects. Formats 1–4 load with it On. This is not a separate remembered device
preference: saving a patch stores the choice; boot starts protected.

## USB MIDI out and MIDI channel

Over USB the keyboard now sends what you play to the computer (DAW): **keys**
(note on/off with velocity), **pitch wheel**, **mod wheel** (CC 1) and the
**sustain pedal** (CC 64). Keys send their octave-shifted note (Octave buttons
apply), not the Scale/Chord-mapped notes Animate plays internally. Knobs,
faders, pads and buttons are not sent. Keys still play Animate as well, so turn
off MIDI echo/thru to the keyboard in the DAW if you hear doubled notes.

GLOBE, then the Scale page: **MIDI CHANNEL** (K6) sets the send channel,
1–16, default 1. It is a device setting, not part of patches; it is remembered
across power-off once the keyboard's patch storage is set up (as POLYPHONY is),
saved about 1.5 s after the last change while no note sounds. Incoming MIDI from
the computer is still accepted on any channel.

## MIDI clock and transport (external sync)

GLOBE, then the Scale page, knobs 7 and 8 (device settings, remembered like
MIDI CHANNEL; not part of patches):

- **MIDI CLOCK** — **INT** (default): the sequencer and arpeggiator run at
  TEMPO. **MIDI IN**: the sequencer steps on incoming MIDI clock (24 ticks per
  beat; one step every 24 ÷ DIVISION ticks, e.g. 6 ticks at 4 steps per beat)
  and TEMPO follows the measured beat, so the arpeggiator and tempo-synced
  modulation follow too. With no clock arriving, a playing sequence waits.
- **TRANSPORT** — **OFF** (default) or **ON**. ON: MIDI **Start** restarts the
  sequence from step 1 (on the next clock tick when MIDI CLOCK is MIDI IN),
  **Continue** resumes at the current step, **Stop** stops it. The keyboard's
  own Play button still works either way.

In FL Studio: enable the keyboard's MIDI output port and **Send master sync**
(Options → MIDI settings → Output). Song Position Pointer is not used.

## Filter mode

GLOBAL, then the Scale page: **FILTER MODE** chooses how Animate's filters run.

- **SLOT** (default, original sound): each of the four slots has its own filter.
- **VOICE**: the four slots are mixed first, then filtered once per note using
  **slot A's** filter type, cutoff and resonance; slots B–D's filter settings are
  ignored. Filtering happens after each slot's envelope instead of before it.
  This needs a quarter of the filtering work (on the PC, total rendering of the
  factory pads fell to 66–83%), so more notes fit before the CPU runs out.

The setting is saved with patches and browser sessions. Original factory sounds
and older patches load in SLOT mode.

## Wave bank

The firmware carries 289 waves: the original four (SINE C3, SAW C3, BELL2 C3,
VOICE2 C3) plus the 285 curated tables in `assets/wavetable-curation.json`
(Korg DWGS and MS2000 waves, Virus tables, Spectral Growl tables), stored as
256-sample frames exactly as the wavetable browser's 256-sample preview plays them.

- **K1 (WAVE)** in the slot parameter view browses the whole bank for the selected
  slot and shows the wave's name. Browsing gives the slot its own wave register
  (slot A uses register A, and so on), so it never changes another slot.
- **Shift + K1** still chooses which of the four registers the slot plays
  (the original SOURCE control); step locks and randomization use registers too,
  so a sequence can switch between a patch's four waves per step.
- Multi-frame tables currently play their first frame.
- Factory sounds VECTOR … USER VECTOR always use the original four waves.

Large randomization scopes are processed incrementally during playback. GLOBE
Audio's RANDOM LEFT readout counts remaining steps. Let it finish before pressing
Apply again; additional Apply presses during that operation are ignored.
Stop/Play is not required to publish edits.
Browser export is available after the pending operation completes.

## About page

GLOBE, then **Left twice**: read-only About page. TLBX-1 Animate, version, build
number, firmware ID SMK-37_982, MMI Studios /
Richard Bakos, credits (based on Melodee by Leo Kuroshita; SMK port by
ChanceTheMaker), license GPL-3.0, tlbx.mmistudios.io.

## USB MIDI diagnostics

**Diagnostic builds only** (`AF_USB_DIAG=1 python3 tools/build.py smk`). Normal
builds have seven Global pages (Audio, Timing, Engine, Scale, Chord, About,
Overload; Overload is GLOBE then Left once, About Left twice) and no USB MIDI /
USB TX pages. With diagnostics, USB MIDI / USB TX sit before About.

GLOBE, then **Left three times** (or Right five times from Audio), opens the read-only
**USB MIDI** page, added to locate why the running firmware does not answer the
updater's identity query. Counters since power-on:

| Row | Meaning |
| --- | --- |
| USB RX PKTS | USB MIDI packets received from the computer |
| SYSEX IN | complete SysEx messages the firmware took for processing |
| ID QUERIES | updater identity queries recognised |
| REPLY QUEUED | identity replies queued for sending |
| REPLY FAILS | replies that could not be queued |
| USB TX PKTS | USB MIDI packets sent to the computer |
| TX WAITING | reply packets queued but not yet sent |
| USB RESETS | USB bus resets |

Read it before and after one **Connect** in the updater. Knobs do nothing here.
The simulator shows --.

**Left twice** opens **USB TX** (diagnostic builds): SUSPENDS (times the host put
the bus to sleep), TX BLOCKED (polls that found a packet still uncollected),
TXCSR HEX, USB FRAME (changes while the computer's 1 ms USB frames run), RESENDS
(diagnostic re-arms after ~100 ms), SIE DEAD (times the firmware judged the USB
hardware unresponsive and stopped using it), ATTACHES (successful USB starts:
1 after boot; each further one is the keyboard reconnecting itself) and SETUPS
(control requests from the host).

## Polyphony diagnostics

GLOBE opens Audio; **Left once** opens the read-only **Overload** page (also
reachable after Chord and USB MIDI with Right). It freezes the first buffer that requests
overload voice removal: total, render, scanner, USB and other microseconds,
voice count at the start of rendering, the budget limit and SCAN IRQS (scanner
interrupts during that buffer, separating interrupt rate from per-interrupt
cost). Unavailable values show --. The record lasts until reboot. It is a
trigger snapshot, not an average and not a diagnosis of which subsystem is faulty.
Knobs on this page do not edit sound parameters.

GLOBE Audio row 2, **POLYPHONY**, sets the voice ceiling from 1 to 8 in steps of one
(default 4). It changes only while no voice is sounding, including release tails.
With on-device patch storage set up (any patch saved once), the value is written
about 1.5 s after the last change, once no voice sounds, and restored at power-on.
Without owned storage the setting returns to 4 at restart. Stored, patch and
session values above 8 load as 8.
GLOBE Audio also shows current active voices, average audio CPU load and cumulative
late buffers. Press Right once for Timing: HELD KEYS counts down keys received
from keyboard and MIDI (not sustained or Hold-latched notes); SHED VOICES counts
voices selected for a one-block fade by the hardware overload guard since boot.
The shared Melodee policy prioritizes released voices and protects the lowest held
note. Global polyphony is an allocation ceiling, not a measured CPU guarantee. These are
read-only diagnostics and do not change sound settings. Hold three physical keys:
HELD KEYS=3 with a rising SHED VOICES count identifies overload removal; a smaller
held-key count points toward input delivery or release handling. Three held keys
with no shedding but one active voice requires further allocator/voice-lifecycle
investigation. ARP intentionally changes the relationship between keys and voices.

The final three Timing rows are **RENDER US**, **IRQ US**, **OTHER US**:
smoothed microseconds per128-frame buffer, with a nominal2902us deadline.
RENDER covers the shared runtime/render call excluding measured scanner/USB
handler bodies; IRQ covers those bodies without double-counting nested scanning;
OTHER covers remaining audio-handler work. IRQ assembly entry/exit overhead is
not separately measured. These diagnostic values are unavailable in the simulator.
Record them while the clicking occurs; they do not change any sound setting.
