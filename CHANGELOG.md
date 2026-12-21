# Changelog

User-visible changes for the standalone Animate firmware for SMK-37 Pro. This consolidated history was established on 2026-12-09 from the implementation and project records. Entries remain unreleased rather than assigning unrecorded
release dates. SMK-37_982 is the update identity, not a semantic release version.

## [0.2.1] - 2026-12-19

- Added a two-pass restore that checks the backup before writing, verifies each sector and commits bank ownership last. Retry an interrupted restore with the updated updater and matching firmware.
- Protected legacy saves during setup. The updater now saves persistent audio with the running instrument’s patches and settings. Complete restores reproduce every audio slot. Older patch-only backups leave audio unchanged.
- Improved USB MIDI recovery and updater port selection during reconnects.
- Fixed G8 smoothing so bypass returns to unity gain.

## [0.2.0] - 2026-12-19

- Added USB MIDI transfers for individual user patches and four persistent single-cycle waveforms. K1 reaches the user slots after the factory waves.
- Added shared SMK-37 storage and verified backup and restore in the updater. Compatible updates keep saves. Confirming an instrument switch erases the previous banks and settings. Back up each instrument before switching.
- Added automatic vectorscope zoom up to 16× for quiet signals while preserving stereo balance and audio levels.
- Added a live Granulator and 64-step G8 gate to the combined four-slot sound. Both start bypassed. GLOBE → Audio K8 selects 8, 12 (default), 16 or 24 grains. G8 K7 switches between PRE and POST FX.
- Added device recall in format 6 user patches and browser projects. Formats 1–5 load with both devices off. Earlier firmware cannot read format 6 saves.
- Reduced sequencer work at note onset by skipping empty parameter locks and decoding packed values directly.
- Added Tape-Deck MIDI recognition to the updater.
- The browser updater now stops if another updater conflicts with the selected keyboard. During the switch to update mode, it checks that the selected output disconnects, other keyboards stay connected and only one matching updater appears. Before installation, it rechecks the device identity and requires both MIDI ports to remain connected with matching IDs.
- When resuming an update, the browser rechecks the MIDI ports after the keyboard replies. It stops if another SMK appears or an original updater port changes.
- **Connect and check** now explains when it clears a verified connection and how to enable installation again with **Start device updater**.
- Fixed Animate updater detection of keyboards running HexR.
- Added `npm run version:sync` for package.json, the README badge and the hosted release version. Hardware and simulator About screens, installer metadata and release assets now use the package version.

## [0.1.3] - 2026-12-16

### Fixes

- Moved USB MIDI streaming from endpoint 1 to endpoint 4 to restore MIDI transmission and device identity responses.
- Preserved USB audio functionality and the existing RAM-based firmware updater.
- Added SynDRM recognition to MIDI discovery, device updater entry and firmware installation.
- Updated browser asset versioning to prevent stale updater modules from loading.
- Added configurable diagnostic build identifiers and updated the About screen to BUILD 9.
- Updated reviewed firmware package metadata, checksums and installation documentation.
- Documented the USB MIDI investigation, diagnostic builds and endpoint resolution.
- Expanded loader regression coverage for cross-firmware device detection.

## [0.1.2] - 2026-12-13

- Added GitHub Actions workflows for release branch builds and tagged firmware publication.
- Added version validation against package.json and release references.
- Configured automated JieLi toolchain installation and SHA-256 verification.
- Added official M-VAVE V016 firmware retrieval and integrity verification.
- Automated portable firmware packaging with versioned filenames and downloadable SHA-256 checksums.
- Protected existing release assets from unintended replacement.
- Updated reviewed application hashes and installation documentation to reflect the storage protection fix.
- Documented repository configuration and release procedures.

## [0.1.1] - 2026-12-11

- Expanded factory sounds to four banks of 16 patches and user storage to four banks of 16 slots.
- Preserved Factory Bank 1 and added Industrial, Ambient and Techno/Trance banks with distinct sounds, vector movement and 128-step compositions.
- Coordinated genre patch tempos and keys with the other SMK instruments.
- Added PATCH Pad 4 bank selection, factory selection on Pads 1–4 and user selection on Pads 9–12, with bank-local browsing and confirmed loading/saving.
- Preserved existing user slots while extending device and browser storage to 64 sounds. A failed read of either storage copy now stops the save before erasing any patches.
- Archived six displaced original compositions as downloadable browser projects.
- Updated simulator controls, factory labels, storage setup guidance and firmware packaging metadata.

## [0.1.0] - 2026-12-09

### Instrument and performance

- Added one Animate vector instrument with four independently editable wavetable slots A–D, a 289-wave bank and sixteen factory sounds, including sequences.
- Added slot playback windows, position modulation, filters and amplitude envelopes; selectable SLOT/VOICE filtering and independent X/Y vector modulation.
- Added one targetable LFO per slot for all twenty slot controls. Source modulation switches the four loaded wave registers. Normal LFO rate adjustment uses 0.1 Hz steps; Shift provides 0.01 Hz steps. Modulation saves with sounds/projects.
- Added Hold, arpeggiation/repeat, scale/chord mapping and optional wheel-to-XY routing.
- Added ten live-editable 128-step sequencing lanes across eight pages, parameter locks, per-slot randomization masks and sound/step/page/all-page targeting.
- Reworked synthesis around block-rate preparation, silent-slot skipping and paired voice rendering across both cores. Retained near-identical sound to the preserved renderer; automatic overload voice removal remains disabled.
- Limited shared polyphony to 1–8 voices, default four. Lowered master output by 6 dB before the limiter, added a global limiter switch/reduction readout and refined release-fader response for short releases within the 0–10 second range.

### Controls, effects and storage

- Added direct A–D and X/Y navigation, a Home screen, guarded preset loading, Shift shortcuts, contextual envelope faders and output visualizers.
- Assigned alternating volume/pan mixer knobs to each slot: K1/K2 A, K3/K4 B, K5/K6 C and K7/K8 D. Added distortion, chorus, delay and reverb controls.
- Added sixteen on-device sound-patch slots after storage setup. Sound patches preserve sound, modulation, effects and musical settings without storing full sequences.
- Added firmware-specific browser project import/export and a hardware-layout simulator sharing the C runtime. Project format 4 stores slot LFOs and migrates formats 1–3 with that modulation disabled.
- Added a visible Home build tag. The current normal configuration retains both cores and USB audio; USB diagnostic pages are opt-in build features.

### MIDI and installation

- Added Global MIDI CHANNEL, internal/external MIDI CLOCK and optional incoming Start/Continue/Stop control. External clock drives sequencing and measured tempo; these device settings are persisted. BUILD 5 introduced clock/transport following.
- Added outgoing key, wheel and sustain MIDI queuing on the selected channel; host reception remains unresolved, as described below.
- Renamed USB manufacturer/product strings to MMI Studios / TLBX-1 Animate SMK37, with audio and updater suffixes, while retaining VID/PID.
- Made the repository's browser updater use the device-updater-first route by default: select the verified package, confirm saved work, start the device updater, then install. A single SMK output is selected automatically; multiple candidates require selection. Direct identity probing remains under Other options.
- Accepted all four TLBX-1 firmware USB names and legacy SMK/Melodee names so users can switch instruments. Made raw MIDI diagnostics opt-in with `?rawlog`.
- Added portable/official-updater packaging, reviewed-candidate checks and a Windows updater launcher. Kept source dependencies local and official stock firmware user-supplied, with separate licensing/provenance for waveform assets.

### Known limitations

- Running-firmware USB MIDI output and reliable cold-start identity replies remain unresolved. The device-updater route is a workaround, not a USB MIDI-out fix. See [the investigation](docs/USB_MIDI_OUT_INVESTIGATION.md).
- Full on-device sequence/project saving, TRS MIDI, arbitrary source import and selectable sample rate/bit depth are not implemented.
