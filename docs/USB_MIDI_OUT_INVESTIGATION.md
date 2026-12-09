# USB MIDI out from the running firmware: open investigation (2026-12-08)

Status: **unsolved, parked by the owner.** Written as a hand-off for whoever picks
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
| 3F: USB polled from main loop (`AF_USB_TIMER=0`), CPU1 off, audio off | **Pending owner test.** Matches the RAM updater's call pattern. |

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
