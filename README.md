# TLBX: Animate firmware

![Static Badge](https://img.shields.io/badge/Version-0.2.1-orange)

## Switching SMK instruments

Use the Library Manager over USB MIDI to export and import individual keyboard user patches. Factory sounds remain read-only. Upload up to four single-cycle waves (256 signed 16-bit samples each). On hardware, turn K1 past the 289 built-in waves to select USER 1–4. Empty slots play the original register wave. A patch references its slot, so keep copies of the associated audio before switching firmware. The simulator uses the built-in wave bank.

All seven instruments share one hardware bank. Compatible updates preserve it. Before switching or migrating, use **Back up saved data** with the original firmware running. A `-complete-` file includes all persistent user audio for Animate, SynDRM, HexR or Tape-Deck. Other instruments save patches and settings only. Unsaved edits, live Tape-Deck recordings and browser projects are excluded. Confirming a switch erases previous banks, settings and user audio.

Use the [updater](web/update.html) with one keyboard connected. After restart, use **Finish storage setup** if needed. Restore a matching backup with the updated browser and firmware. The updater checks the file and restores the bank, then restores and verifies audio in the original slots. Empty slots in a complete backup clear the corresponding overrides. Older patch-only files leave audio untouched. If interrupted, keep the file and retry the full restore. Restart to reload settings.

## GitHub firmware releases

Set the Actions variable `SMK37_V016_URL` to a direct public HTTPS download of the [official V016 input](assets/stock/README.md). Use a URL without credentials because pull requests can read it. The workflow verifies the stock hash and requires the JieLi 20260730.1 tools on GitHub-hosted Linux.

Set `package.json` to X.Y.Z and target `release/X.Y.Z`. PRs build the proposed merge and retain the portable update and checksum as Actions artifacts. After merging, push tag `vX.Y.Z` at the release commit. Branch pushes with a matching tag and tag pushes publish `TLBX-Animate-SMK37-Firmware-X.Y.Z.bin` and its SHA-256 file to the GitHub Release. Different existing assets are never overwritten. The raw candidate and stock file are excluded. Review changed application and loader hashes in `tools/package-review.json` before tagging.

See [CHANGELOG.md](CHANGELOG.md) for consolidated changes and current MIDI/updater limitations.

This firmware brings a reduced version of the Animate vector synthesizer to the M-VAVE SMK-37 Pro. It has four wavetable slots A–D: **one instrument, one sequencer with ten 128-step lanes**, and a 289-wave bank. It is unofficial and not affiliated with M-VAVE.

## Current hardware baseline

**New candidate (2026-12-10):** four factory and four user banks of sixteen patches, with PATCH → Pad 4 bank selection. Bank 1 and user saves are preserved; Banks 2–4 are Industrial, Ambient and Techno/Trance, with 128-step compositions. Six displaced originals are available as [archived browser projects](web/legacy-factory.html). See [patch banks](docs/PATCH_BANKS.md) for navigation and validation, and `build/smk/package-report.json` for the current packaged hashes. Physical save/reboot/load and listening checks for this candidate remain pending.

The build installed on 2026-11-30 is working well on the owner's SMK-37 Pro. The owner reports no further audio-processing issues so far. Preserve this working baseline; earlier reports of clipping and voice loss describe older builds, not a currently reproduced fault.

- Current portable update: `build/smk/animate-update.bin`; the package report identifies the exact local candidate. Earlier hashes in [INSTALL.md](docs/INSTALL.md) belong to their dated builds.
- Polyphony: **1–8 voices, default 4**. Previously saved values above eight clamp to eight. Change the limit while no voices are sounding.
- Master output is 6 dB lower before the limiter for improved headroom.
- Scanner pacing and silent-slot skipping reduce processing work. Optional **FILTER MODE: SLOT / VOICE** selects per-slot filters or slot A's filter applied to the combined voice. Automatic overload voice shedding remains off.

This is owner-reported musical use, not an exhaustive maximum-load or feature acceptance pass. Detailed patch save/power-cycle/reload and tactile-control acceptance have not been separately recorded.

## What is implemented

- Four wavetable slots A–D with individual controls, envelopes, filters, playback windows, position modulation and independently masked randomization.
- The original four waves plus 285 curated tables, browsed by name with K1. Four factory banks contain 64 sounds, 58 with sequences. Every factory sound is an Animate patch using this same engine; the sound names do not identify other engines.
- Independent X/Y vector modulation, Hold, arp/repeat, scale/chord mapping, pitch/mod wheels and optional wheel-to-XY routing.
- One targetable LFO per slot: all twenty slot controls, including pan and the four loaded source registers. **Shift + PARA → Left** opens SLOT LFO; pads **1–4** switch slots, K1 selects the target and K4 sets depth. New modulation defaults off and saves with sound patches and browser projects.
- Ten live-editable sequencing lanes, each with 128 steps across eight pages, parameter locks and targeted step/page/all-page randomization. Edits work during playback; Stop/Play is not required to apply them.
- Mixer knobs alternate volume/pan: K1/K2 slot A, K3/K4 B, K5/K6 C, K7/K8 D.
- Home navigation, guarded patch loading/saving, output visualizers and a hardware-layout browser simulator sharing the C runtime.
- Four user banks provide 64 on-device **sound-patch** slots after storage setup. These preserve sound, modulation, effects and musical settings, **not the sequencer project**. Browser project export/import preserves the full instrument and sequence.

For direct access, press **PARA**, then pads **1–4** for A–D or **5/6** for X/Y modulation. **Shift + PARA** opens X modulation from any view. See [CONTROLS.md](docs/CONTROLS.md) for the complete control map.

## Simulator status

The simulator was rebuilt from the shared firmware source on 2026-12-10, including the bank browser and 64 browser-persistent user slots. Browser saves are separate from device storage; this does not establish hardware acceptance.

After rebuilding, serve **this repository's root** and open [http://127.0.0.1:8795/web/](http://127.0.0.1:8795/web/), then enable audio. The updater is at `/web/update.html` on the same server.

## Build and run

Linux x86-64 or WSL; details are in [BUILDING.md](docs/BUILDING.md). Run these commands from this repository's root:

```sh
# Tools: C compiler, Python 3.10+ with venv, Node.js 22+, curl, xz
python3 -m venv build/venv
. build/venv/bin/activate
python -m pip install -r requirements-dev.txt

# Native checks
python tools/check_runtime.py

# Simulator: install Zig 0.13.0 on PATH or set ZIG to its executable
python tools/build_wasm.py
python -m http.server 8795 --bind 127.0.0.1

# Hardware: run separately after stopping the server
sh vendor/melodee/tools/get_toolchain.sh "$PWD/tools-local/jieli"
export JIELI_TOOLCHAIN="$PWD/tools-local/jieli/toolchain"
python tools/build.py smk
```

Build products are in `build/smk/`. Packaging an installable update additionally requires the user-supplied official SMK-37 Pro V016 firmware; it is not distributed here. See [assets/stock/README.md](assets/stock/README.md), then run `node tools/package.mjs`. Packaging retains the reviewed-candidate hash check. Follow [INSTALL.md](docs/INSTALL.md) for device installation and storage setup.

Source dependencies, curated WAVs and reference fixtures are local to this repository. Compilers are installed separately; no other source checkout is required. See [REPOSITORY.md](docs/REPOSITORY.md).

## Remaining capabilities

These are possible future extensions, not requirements to keep changing the working audio engine:

- Full on-device sequence/project saving.
- TRS MIDI.
- User-selectable sample rate and bit depth; current audio is 44.1 kHz / 16-bit PCM.
- Continuous scanning of multi-frame tables and arbitrary sample playback.

Browser projects are firmware-specific, not interchangeable with other applications' project formats. The current maintenance work is simulator alignment and recording any additional real-world findings. There is no current evidence requiring another DSP rewrite.

## Implementation references

The active voice kernel is `src/baseline/voice_kernel.c`, with block-rate preparation and voices paired across CPU0/CPU1. Its sound contract is near-identical output relative to the preserved per-sample renderer, not bit-identical output. See [SOUND_CONTRACT.md](docs/SOUND_CONTRACT.md), [HARDWARE_BUILD.md](docs/HARDWARE_BUILD.md) and [PERFORMANCE.md](docs/PERFORMANCE.md). Historical parameter comparisons are in [DESKTOP_PARITY.md](docs/DESKTOP_PARITY.md); they are not the current implementation-status checklist.

`reference/desktop_voice.c/.h` is an abandoned, unbuilt experiment, not the active synthesis implementation. Preserve the established sound and control contract when making future changes.

## License

Firmware code is GPL-3.0-only ([LICENSE](LICENSE)), with Melodee/Felucca and other attribution in [LICENSING.md](LICENSING.md). Third-party Korg, Access Virus and Spectral Growl waveform data and the stock M-VAVE packaging input are not covered by that code license. Preserve their separate provenance and publication qualifications.

## Release version

Run `npm run version:sync` to increment the patch version or
`npm run version:sync -- X.Y.Z` to set a specific version. The command
updates package.json, the README badge and, inside the TLBX-1 workspace,
the expected docs release version. Run `npm run version:sync -- --check`
to check these values without changing them.

The hardware and WASM builds read package.json for **GLOBE → About**.
Rebuild both after a version change, then package the firmware and refresh
the docs snapshot. The hosted installer checks the downloaded version.
Review the new candidate and refresh tools/package-review.json before packaging.
Use matching `release/X.Y.Z` and `vX.Y.Z` refs for release builds.
