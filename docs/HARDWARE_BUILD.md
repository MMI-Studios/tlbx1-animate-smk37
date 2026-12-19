# Animate 982 hardware build

## Current baseline

The application installed on 2026-11-30 is 433348 bytes, with portable update
hash `dd34b507917a397b2541d722ba02baf90aced3e5900b73f2670c1a0cc62a7fd8`.
The owner reports good operation and no further audio-processing issues so far.
See [INSTALL.md](INSTALL.md) for complete artifact hashes. This is musical
hardware feedback, not an exhaustive benchmark or storage/peripheral acceptance.

## Architecture

The dedicated board entry uses the vendored SMK scanner, audio DMA, USB/MIDI,
USB audio, LCD transport, guarded patch storage and RAM updater. Animate is the
only synthesis engine; its sequencer has ten lanes. The active voice kernel is
`src/baseline/voice_kernel.c`, compiled through the separate Animate bridge.

Voices are paired across CPU0 and CPU1, with block-rate preparation and
SRAM-resident rendering, interrupt code, lookup tables and worker state.
`AF_DUAL_CORE=1` is the default. The old whole-block offload design is not the
current renderer. Optional device code runs in RAMTEXT and grain capture reserves
32 KiB inside the audio arena at startup. The linker reserves 48 KiB for core DSP code and the build retains
a minimum 152 KiB audio arena. Refer to the generated manifest for the actual
linked addresses and sizes of a particular build.

Current performance/output choices:

- Slower scanner pacing reduces interrupt work; time-based velocity handling
  remains. Detailed key/pad/encoder feel acceptance is not separately recorded.
- Slots below the activity threshold (about -72 dB) are skipped.
- SLOT filtering preserves individual slot filters; VOICE filtering applies
  slot A's filter to the combined voice. Patch/session version 3 stores the
  choice, with older versions defaulting to SLOT.
- Polyphony is 1–8, default 4. Old stored values above eight clamp to eight.
- Master mix is reduced 6 dB before the limiter, with a level correction to one
  factory Animate patch. Automatic overload voice shedding remains disabled.
- Fully open filters are not bypassed: they are not transparent, and bypassing
  them would change the sound.

The sound contract is near-identical output against the preserved per-sample
reference; see [SOUND_CONTRACT.md](SOUND_CONTRACT.md). Historical investigation
and earlier failed measurements remain in [PERFORMANCE.md](PERFORMANCE.md).

## Build and packaging

Follow [BUILDING.md](BUILDING.md), then run `python3 tools/build.py smk`.
`board`, `bridge` and `objects` are intermediate targets, not installable images.
Output goes under `build/smk/`.

The build checks RAM placement, multicore boundaries, flash/stack limits and
the audio reserve. Loader/storage tests exercise interrupted writes, corruption,
protected ranges and provisioning. These automated checks do not prove physical
recovery or storage latency.

`node tools/package.mjs` requires the reviewed hashes in
`tools/package-review.json`, the completed build manifest and the separately
supplied official Pro016 input. It creates the model-specific packages and
portable update without opening or writing a device. See [INSTALL.md](INSTALL.md)
for installation, identity-timeout behavior and recovery limitations.

## Output, display and persistence

Hardware consumes Q15 output with the inherited final DMA scaling. USB capture
contains master left/right in the first two channels of the inherited
four-channel descriptor; it is not ten-lane stem capture. TRS MIDI is not
connected in this board entry. Current audio is 44.1 kHz / 16-bit PCM.

LCD updates use command caching and changed-row transfers. Normal screens are
checked every 40 ms; visual analysis/plots at most every 100 ms. Splash rendering
is outside interrupts and can be dismissed by input.

Sixteen on-device sound-patch slots use verified dual-copy storage. Full
sequence/project persistence remains browser export/import. A confirmed first
Save can claim erased storage; unrecognized nonblank storage requires backup
and explicit provisioning. Save/load/provisioning pause audio during storage
work. Detailed save/power-cycle/reload acceptance and physical save latency
have not been recorded.

The simulator was rebuilt on 2026-12-04 with the targetable slot LFOs. Native and
WASM regression checks passed; hardware acceptance of that addition is pending.
See INSTALL.md for the candidate and the separately accepted installed baseline.
