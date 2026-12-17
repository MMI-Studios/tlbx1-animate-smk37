# USB MIDI out from the running firmware: open investigation (2026-12-08)

Status: **cause found and fix confirmed on hardware, 2026-12-16 (BUILD 3H): USB-MIDI on bulk EP4 works; on EP1 it never does in the application.** Roll-out pending (see the end). Written as a hand-off for whoever picks
it up. Applies to Animate and, by shared code, Void-Seed, FMMI, MonoMI and most
likely the original melodee-smk app.

## Symptom

- Host -> keyboard USB MIDI works: identity queries, notes from a DAW, setup.
- Keyboard -> host USB MIDI (EP1 IN, bulk, 0x81, 64 bytes) is never collected:
  - Windows 11 (usbaudio.sys, Windows MIDI Services): no data, no error; FL Studio
    sees the port but no notes; the updater's identity query gets no reply.
  - Android (MIDI Scope): the keyboard enumerates fully, but the phone resets and
    re-enumerates it each time the MIDI port is opened (new device number).
- Exception: the RAM updater (PID 0x0002) always delivers its replies, and the
  application's identity reply has arrived right after an updater install
  (`fm1_core_reset()` restart). Every later attempt failed, including a cold boot,
  a replug while running, and FL Studio after that same install.

## Evidence (diagnostic builds, Global USB MIDI / USB TX pages)

| Build | Result |
| --- | --- |
| USB TX diag (Windows) | TXCSR1 stays `03` (TxPktRdy + FIFO not empty); bytes in the FIFO are a correct reply `04 F0 00 32 04 45 58 01 04`; experimental flush+re-arm every ~100 ms (hundreds of times) never collected; USB frames keep running. |
| 3D (Android) | ATTACHES 1, SIE DEAD 0, SUSPENDS 0 (no self-reconnect, no sleep); USB RESETS 8, SETUPS 150 (host resets); TX PKTS 6, TXCSR 03. |
| 3E: CPU1 off, USB audio off | Still fails on Android (faster reset cycle, MIDI-only descriptors) and in FL Studio. Load / isochronous traffic ruled out as the cause. |
| MIDI-only (earlier) | Fails. USB audio composite ruled out. |
| 3F: USB polled from main loop (`AF_USB_TIMER=0`), CPU1 off, audio off | **Fails** (owner, 2026-12-16, rebuilt from current source, update.bin `1554773f…`): no notes, no identity reply; polling context ruled out. |
| 3G: 3F + `AF_USB_EP1_FIX=1` (EP1 DMA count cleared, TXMAXP 8) | **Fails** (owner, 2026-12-16, update.bin `966efe07…`): TXCSR 03, RESENDS 45342, ATTACHES 1, SIE DEAD 0, SETUPS 22. Whether the host still reports babble was not captured. |
| 3H: 3F + `AF_USB_MIDI_EP4=1` (MIDI on bulk EP4 0x84/0x04 like stock, bcdDevice 3.04) | **Works** (owner, 2026-12-16, update.bin `7b25f048…`): DAW receives notes, identity reply arrives, TXCSR 00 (TX BLOCKED 3250, RESENDS 16, ATTACHES 1, SETUPS 22). |

Also ruled out: cables, both PC ports, browsers, Windows MIDI Service restart,
stale Windows device entries (removed; renamed USB strings), port naming.

## Code facts

- `usb.c` is byte-identical to `melodee-experiment/resources/melodee-smk` apart
  from TLBX string override and `USB_DIAG` counters; HAL `fm1_usb.h` identical.
- App: `usb_start()` early in `smk37_cstart`, then `usb_poll()` from the 2 kHz
  TIMER5 ISR (`melodee_smk_usb_irq.h`), same as melodee-smk.
- RAM updater (`vendor/melodee/firmware/loader/smk37_loader.c`): same `usb.c`
  (`MELODEE_LOADER`), `usb_poll()` in a tight main loop, reads INTRTX1/2 and
  INTRRX1/2 (app reads only the *1 registers).
- EP1 setup (`ep1_config`, on SET_CONFIGURATION): TADR=`ep1tx`, RADR=`ep1rx`,
  TXMAXP=0xFF, TXCSR1=0x48, TXCSR2=0, RXCSR1=0x90. EP0 IN (descriptors) works.
- Buffers: app `ep0buf` 0x01c091f0, `ep1tx` 0x01c09234, `ep1rx` 0x01c09274;
  loader `ep1tx` 0x01c0c798. Same SRAM region.

## Untested next steps

1. 3F result (main-loop polling). If it works: the ISR call context is at fault.
2. Stock SMK-37 Elite (untouched) on Android MIDI Scope: confirm a known-good
   device and capture its descriptor dump; compare endpoint setup.
3. Compare EP1 IN setup with the JieLi AC79 SDK / stock firmware: TXMAXP units
   (0xFF vs 64/8), TXCSR2 MODE bit (0x20) for an endpoint with both directions,
   CON0 endpoint-enable bits, EP_CNT semantics.
4. Restart-state difference: app after `fm1_core_reset()` vs after power-on.
5. USB protocol analyser or USBPcap on Windows to see whether IN tokens to 0x81
   are issued and how the device answers.

## Code comparison (2026-12-16)

EP1 setup (`ep1_config`), `ep1_tx`, `ep1_rx`, `usb_start` and `fm1_usb.h` are the
same in SynDRM, Animate, melodee-smk and the original FM-1 Melodee
(`melodee-experiment/resources/melodee`), apart from FM-1 host mode, the audio
layout, names and `USB_DIAG`. The RAM updater runs the same register writes on
buffers in the same SRAM region, and nothing in the application reprograms the PLL
after `usb_start`, so a wrong register value is unlikely. Remaining differences
between the working updater and the application: polling context (2 kHz TIMER5 ISR
vs tight main loop, plus INTRTX2/INTRRX2 reads), restart path (stock boot vs
`fm1_core_reset()` from the updater) and USB PID. JieLi SDK register semantics
(TXMAXP units, TXCSR2 MODE) remain unverified: no SDK or decoded stock firmware in
the repository. SynDRM saved-data backup (BUILD 7) is blocked by this issue.

## USB capture (2026-12-16): the first keyboard -> PC read fails with babble

USBPcap on Windows, BUILD 3F (USB polled from the main loop, MIDI only), saved as
`build/review/usb-3f.pcapng` (not committed). The keyboard enumerated twice
(replug): addresses 42 and 43, both VID 1209 PID 0001. Descriptors are as
intended: interface 1 (MIDI streaming) has bulk EP 0x01 OUT and 0x81 IN, both
wMaxPacketSize 64.

- Address 43, 20.111 s: right after configuration, `usbaudio` posts 16 bulk IN
  reads on 0x81. 1 ms later the first one completes with
  **USBD_STATUS_BABBLE_DETECTED (0xC0000012)**, no data. The other 15 never
  complete in the remaining 27 s, and no pipe reset is issued.
- 80 bulk OUT transfers on 0x01 complete normally (PC -> keyboard works).
- Address 42 (before the replug): 15 IN reads on 0x81 were pending and were
  only completed as cancelled (0xC0010000) when the cable was pulled.

Reading: on the first IN transaction the keyboard transmits more than the host
expects (longer than wMaxPacketSize, or past the end of the frame). The host
controller halts the endpoint, Windows' class driver does not recover it, so no
later IN token reaches EP1: the keyboard's next packet then waits forever
(TXCSR1 stays 03, as the USB TX page showed), and Android resets the device
instead. This explains every symptom recorded above. Candidate causes, both in
`ep1_config` / `ep1_tx`: TXMAXP written as 0xFF (if the register counts 8-byte
units, the controller allows packets up to 2040 bytes instead of 64), and EP1's
DMA count register (`FM1_USB_EP_CNT(1)`) never set before the first IN. Why the
RAM updater does not hit this is not yet known.

## Status 2026-12-16 and where to pick up

Ruled out so far: cables, PC ports, browsers, Windows MIDI Service, stale device
entries, port names, the USB audio composite (MIDI-only builds), CPU1 and audio
load (3E), the 2 kHz timer-interrupt polling context (3F), the driver hand-off
after an updater install (a plain replug and a power-button cold start fail too;
Windows registers each arrival with `usbaudio` / `wdma_usb.inf`, status OK, though
no connect sound plays), and TXMAXP 0xFF / an uninitialized EP1 DMA count (3G).
Established: PC -> keyboard works; the host's first keyboard -> PC read ends in
babble and the endpoint stays halted (capture above). The RAM updater, with the
same `usb.c`, delivers its replies on the same unit and port.

Owner's open question: whether this SMK-37 unit is defective, given that other
firmware for this hardware does not report the problem. Next steps, no new
firmware needed:

1. Same test on the owner's second SMK-37 with a normal build (e.g. SynDRM BUILD 7
   or Animate BUILD 8): notes into a DAW, Connect and check.
2. M-VAVE stock firmware on this unit: do its keys reach a DAW over USB? If yes,
   the hardware's send path works and the fault is in our firmware's setup.
3. Melodee on the owner's FM-1s (the upstream this USB code comes from): does its
   USB MIDI out work there?
4. If it is firmware: one USBPcap capture with the running firmware failing and then
   the RAM updater answering (Start device updater) on the same port, for a
   wire-level comparison.

Result of step 1 (owner, 2026-12-16): the owner's second unit is an **SMK-37
Elite on M-VAVE stock firmware** (identity `SMK-37 Elite_016`, ports "SMK-37 Elite
Midi"). On the same PC, USB port and cable, the DAW received its notes at once, and
Connect and check received its identity reply (the updater then correctly refused
it as not a custom loader; nothing was programmed). So keyboard -> PC USB MIDI works
on this PC with stock firmware. This changes two things at once (unit and firmware),
so it does not yet separate a unit defect from our firmware; the Pro's own RAM
updater answering on the Pro argues that the Pro's USB hardware can send. Cheapest
discriminating data without flashing: a USBPcap capture of the Elite (replug, play
keys) as a known-good reference for its descriptors and endpoint behaviour.

Stock reference capture (owner, 2026-12-16, `build/review/usb-smk-stock.pcapng`, not
committed): SMK-37 Elite on M-VAVE stock firmware, same PC, port and cable, replugged
and played. Compared with ours (capture above):

| | M-VAVE stock (Elite_016), works | Ours (Animate 3F), fails |
| --- | --- | --- |
| IDs | VID 0x4353, PID 0xB74B | VID 0x1209, PID 0x0001 |
| Device class | 00 (per interface, no IAD) | EF/02/01 (IAD composite) |
| Interfaces | 0 audio control, 1-2 audio streaming (EP 0x02 iso OUT, 0x83 iso IN, 288 bytes), 3 audio control, **4 MIDI streaming** | 0 audio control, **1 MIDI streaming** (audio off in 3F) |
| MIDI endpoints | **bulk 0x84 IN / 0x04 OUT**, 64 bytes | **bulk 0x81 IN / 0x01 OUT**, 64 bytes |
| First IN reads | stay pending (NAK) until a key is played, then complete with data | first read fails with babble 1 ms after it is posted, with no key played |
| Key traffic | 8-byte packets, each note sent on cables 0 and 1 (`09 90 3e 3e 19 90 3e 3e`) | none |

The stock firmware answers IN tokens with NAK while it has nothing to send; ours
produces babble on the very first IN token, before any MIDI could have been queued
(assuming nothing is sent at configuration), which points at EP1's transmit-side
state after `ep1_config`, not at packet contents. The stock firmware runs MIDI on
EP4, which on this chip has its own DMA register block (`FM1_USB_EP4_*`, used by our
USB audio input). Candidate diagnostic build: MIDI streaming moved to EP4 bulk
0x84/0x04 like stock, in a MIDI-only build where EP4 is otherwise unused. Why the RAM
updater can use EP1 is still unexplained.

Diagnostic switches kept in `tools/build.py` (all default off; the default build
reproduces the reviewed package): `AF_USB_DIAG`, `AF_USB_TIMER`, `AF_USB_AUDIO`,
`AF_DUAL_CORE`, `AF_USB_EP1_FIX`, `AF_BUILD_TAG`. Builds kept under `build/`:
`smk-3f-run1`, `smk-3f`, `smk-3g`, `smk-3g-run2`; the capture is
`build/review/usb-3f.pcapng` (not committed).

## Fix confirmed (2026-12-16) and roll-out plan

BUILD 3H (MIDI on bulk EP4, 0x84 / 0x04, like M-VAVE's stock firmware) delivers
keyboard -> PC USB MIDI on the owner's SMK-37 Pro: notes reach the DAW and the
identity reply arrives. Every EP1 build failed. Why the RAM updater can use EP1 is
still not understood; it keeps EP1 (unchanged, it is the recovery path).

Our USB audio uses EP2 (0x02 OUT, 0x82 IN) and EP3 (0x83 feedback) only, so EP4 is
free with audio on, the same split as stock (audio on 2/3, MIDI on 4). Roll-out:

1. Make EP4 the default for the application in every firmware's `usb.c` copy
   (SynDRM, Animate, Void-Seed, FMMI, MonoMI; the copies differ only in TLBX
   diagnostics), with USB audio allowed; bump bcdDevice for each layout (MIDI-only
   and with audio) so Windows rereads the descriptors. RAM updater stays on EP1.
2. Hardware check with USB audio on (Out/In devices plus MIDI) before release.
3. Then SynDRM saved-data backup/restore (BUILD 7 protocol) can be tested.

Roll-out progress:

- 2026-12-16 SynDRM BUILD 8: EP4 default in `syndrm-firmware/vendor/melodee/firmware/src/usb.c`
  with USB audio on (bcdDevice 3.07; MIDI-only layout 3.04), `USB_MIDI_EP1=1` escape
  hatch; RAM updater byte-identical. update.bin `c0bb591f…`. **Owner hardware check
  passed** (DAW MIDI, Connect and check, backup/restore, USB audio on).
- 2026-12-16 same patch: Animate BUILD 9 (update `a973d3a0…`; 3G/3H switches removed),
  Void-Seed BUILD 3 (`536399ee…`), FMMI BUILD 3 (`09cee61b…`), MonoMI BUILD 3
  (`f0e30250…`). RAM updaters byte-identical in each, reproducible, all tests pass.
  Not yet tested on hardware.
