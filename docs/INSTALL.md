# Animate 982 installation and build history

## Local bug-fix candidate

These files match the application pinned in [package-review.json](../tools/package-review.json)
and its offline `build/smk/package-report.json`. GitHub releases rename the portable
update without changing its bytes.

This candidate has not been tested on hardware. Complete backups include custom waves.
Use the matching updater for restore.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `animate-candidate.bin` | 525824 | `4672a326771a877c6a728f9b1d904e10f128974f21791e834f5cb40d7c485714` |
| `animate-update.bin` | 627712 | `1f005668ed9bb286795729fc11f5a8976698336d1f9a33be010945552006f318` |

## Previous builds

BUILD 11 (2026-12-17) restores the core DSP memory layout and reduces
sequencer work. The owner confirmed the optimizations passed manual
testing on the SMK-37 Pro on 2026-12-18.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `animate-candidate.bin` | 513792 | `10ebec52e1de0d1071c33b393e95ef357bc5548b219837459951e91d31627669` |
| `animate-update.bin` | 627712 | `6041d54afac82dd2f92f83dcd492d0a51710651538a12c4007cb3f578e443c07` |

BUILD 10 (2026-12-17) adds Granulator and G8. The audio and storage checks
passed locally. The owner reported unusable performance on the keyboard.
Hold this build from release. Older builds cannot load format 6 patches.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `animate-candidate.bin` | 513616 | `97d3c7f342647316f6d2a4940a65813e73296bc14cc0ad44dc8209a033a7d556` |
| `animate-update.bin` | 627712 | `45829edd105c65e6920c3e74305a1e8773562506f59a59fec70bd507a04b920c` |

BUILD 9 (2026-12-16): BUILD 8 plus USB-MIDI on bulk endpoint 4 (0x84 / 0x04) with USB
audio on, the fix found with diagnostic BUILD 3H (see
[USB_MIDI_OUT_INVESTIGATION.md](USB_MIDI_OUT_INVESTIGATION.md)); same `usb.c` change as
SynDRM BUILD 8, which passed the owner's hardware check. bcdDevice 3.07. RAM updater
unchanged (`7b52a370…`). The 3G/3H diagnostic build switches are removed. Reproducible;
all checks pass. Not yet tested on hardware.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `animate-candidate.bin` | 508992 | `070937bd0f73f23eb5beedcdafd05bea3c2a9226af78d4e7c8c6fcb5a37dc9c8` |
| `animate-update.bin` | 627712 | `a973d3a065195ece5a40b2ef5c5365dbf5da6d3ea282196b2134d78012c333ba` |
| `Animate-SMK-37-Pro_982.fwsc` | 705252 | `3450b8109bf7d0e187111fd3a02237e6b4e74a2cdc01b55a13f98926f1ada1f6` |
| `Animate-SMK-37_982.fwsc` | 705252 | `6a6ed8c397ee300381755b935686e9f01339febd9583fe16dde7f6fe7fbee9ef` |

Previous reviewed package, BUILD 8 (storage read-error fix): candidate `a830a44f…`,
update `16a41cc0…`; its files are kept in `build/smk-release-build8/`.

## Diagnostic candidate 2026-12-16: "BUILD 3H", USB-MIDI on endpoint 4

3F's settings plus `AF_USB_MIDI_EP4=1` (usb.c, application only): USB-MIDI streaming
moves from bulk EP1 (0x81 / 0x01) to bulk EP4 (0x84 / 0x04), the layout M-VAVE's
stock firmware uses, through EP4's own DMA registers. MIDI-only (USB audio off);
bcdDevice 3.04 so Windows reads the new descriptors. The RAM updater embedded in
the application keeps EP1 and is unchanged. About shows BUILD 3H. Built twice with
identical output; the default build still reproduces the reviewed package above.
Temporarily pinned as the packaged release; the reviewed BUILD 8 files are kept in
`build/smk-release-build8/`. **Owner hardware test 2026-12-16: works.** The DAW
receives the keyboard's MIDI, Connect and check gets the identity reply, and the USB TX
page shows TXCSR 00 (packets collected; was 03 on every EP1 build).

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (502,208 bytes) | `2eaa82cea8e782c26bd65ef55206beec1ab52cf9455acca014933eeca13d82f7` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `7b25f048c8c0b91b4425237a18f57c930fe5144c925ce0264eef5f25236c10b2` |
| `Animate-SMK-37-Pro_982.fwsc` | `4cbdd7fd19ad7fd0667b7c0206552076bb4c03ea272081f49c6158660b8fe3b4` |
| `Animate-SMK-37_982.fwsc` | `8270509c043df52f355614b10c1825ca9389fda8bce6c0e056768bce6a913b31` |

## Diagnostic candidate 2026-12-16: "BUILD 3G", EP1 IN setup change

3F plus `AF_USB_EP1_FIX=1` (usb.c `ep1_config`, application only): EP1's DMA byte
count is cleared before the FIFO flush and TXMAXP is 8 (64 bytes if the register
counts 8-byte units) instead of 0xFF. Tests the babble error seen in the
2026-12-16 USB capture ([USB_MIDI_OUT_INVESTIGATION.md](USB_MIDI_OUT_INVESTIGATION.md)).
About shows BUILD 3G. Built twice with identical output; the RAM updater is
unchanged, and the default build still reproduces the reviewed package above.
Owner hardware test 2026-12-16: **fails** (no notes, TXCSR 03). The packaged release is back to the reviewed BUILD 8 above; 3G is kept in `build/smk-3g-run2/`.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (502,224 bytes) | `f33c9fd618700443a2725f6d69de1ede68c29f4cd04650df6f76b41adb48e953` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `966efe07f5d00f771325c98e12b930037dd9f71a0a6e17fe767ff92fe680a273` |
| `Animate-SMK-37-Pro_982.fwsc` | `f51e6e4099d2826b7dfbefe4298ae76b846345e5dd68b8a7c9eae37826bddbcc` |
| `Animate-SMK-37_982.fwsc` | `6cd4c7caaa12693c72b754e1cf0208a2f842142dd4f09a006c746c430a9e1dda` |

## Diagnostic candidate 2026-12-16: "BUILD 3F" rebuilt from current source

Temporary, for the USB MIDI out investigation
([USB_MIDI_OUT_INVESTIGATION.md](USB_MIDI_OUT_INVESTIGATION.md)). Current Animate
source (BUILD 8) with the 3F settings: USB polled from the main loop like the RAM
updater (`AF_USB_TIMER=0`), USB TX counters (`AF_USB_DIAG=1`), second core off,
USB audio off; About shows BUILD 3F (`AF_BUILD_TAG=3F`). Built twice with
identical output. Not tested on hardware. While it is packaged, `tools/package-review.json`
and `web/update-release.json` pin it; the reviewed BUILD 8 files are kept unchanged in
`build/smk-release-build8/`. Owner hardware test 2026-12-16: **fails**. Restored
afterwards: both JSON files pin the reviewed package again and its files are back in
`build/smk/`; 3F is kept in `build/smk-3f/`.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (502,224 bytes) | `4a5f061d9e0dafb9e835d42b946fc953647867fa6e64c039296738f43451c46a` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `1554773fdadcacd99dfcca152889ec2a2d5154ec39da9ebcef0564e0009342cf` |
| `Animate-SMK-37-Pro_982.fwsc` | `85d8a1fecf04eca4795ddbe6f1a55e42194bfbdc783bf3c65bb32067f0ba49a2` |
| `Animate-SMK-37_982.fwsc` | `94b55e62f1f6e67aa02c9d52c30024dc53652da9975c753cb4b79e310bcadf14` |

## Candidate 2026-12-10: four factory and four user banks

PATCH → Pad 4 selects banks: Pads 1–4 factory, Pads 9–12 user, sixteen
patches per bank. Existing factory sounds and the original sixteen user saves
are retained. The additional user banks share verified A/B storage records;
initialization remains an explicit backed-up operation for unowned, nonblank
storage. See [PATCH_BANKS.md](PATCH_BANKS.md) for the controls and scoped checks.

Native/audio/storage regressions, WASM and SMK builds, browser save/reload and
offline packaging passed. No device was flashed; physical save/reboot/load and
new-preset listening remain unverified.

| File under `build/smk/` | SHA-256 |
| --- | --- |
| `animate-candidate.bin` | `4152c6cb96851dcc3e2203a5476cb7d0548c24e34a5e3fca7a35c0f901a61c19` |
| `animate-update.bin` | `a01d8bcd218446535ec415b6ba07a70c460ab0c94dbe92b3941b44aedbd12ada` |
| `Animate-SMK-37-Pro_982.fwsc` | `ef320bcd817f98391f39a34bc2ad265fff029aa496832f24239e07bec6161602` |
| `Animate-SMK-37_982.fwsc` | `b906a8ece51f0b303f00f12a58535b2ba06034a5ed9708fe8234278d5746619b` |

## Candidate 2026-12-09e: About page "BUILD 7" and website

About page: build number on its own line below the version (BUILD 7), website
**tlbx.mmistudios.io**. Supersedes 2026-12-09d. Reproducible; tests pass. Not
tested on hardware.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (438368 bytes) | `183315e4899125da497a2f9b6b83db401441143c8eab863539598f614216101f` |
| `animate-update.bin` | `e4073b2bcde0564abde4774ca317e216419a147e05010200b4aba0946908d5eb` |
| `Animate-SMK-37-Pro_982.fwsc` | `c7738d2bed75599bcd35ffec27581e55dae545855bc5de7cd777766731ab6087` |
| `Animate-SMK-37_982.fwsc` | `5a501d6d1668e03ad60db4f4160bd8ff9f0b23224a7af114353c6192a5801ebd` |

## Candidate 2026-12-09d: "BUILD 6": Global About page

Global gains a read-only **About** page just before Overload (Overload stays Left
once from Audio; About is Left twice): name, version, firmware ID, MMI Studios /
Richard Bakos, Melodee credits, GPL-3.0, tlbx.mmistudios.io. Includes every
earlier change. Reproducible; tests pass (About drawn within the command budget).
Not tested on hardware.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (438368 bytes) | `fa73bd56a3d766e0af307eede8e82057152f50c53d79650c183c0ef0794e763c` |
| `animate-update.bin` | `b8909a1846b83a7e3425ec082c8861467c107e02eea14b677629740fcbd9abd5` |
| `Animate-SMK-37-Pro_982.fwsc` | `488e77b1254c0eb7d58d69078184d0c0d9c903c4cfb1a5db00137406e03342b5` |
| `Animate-SMK-37_982.fwsc` | `311c9d4f4d200894ccfc7da2e2f264bbad85046427727869867dd0c6a798bd05` |

## Updater pages: all TLBX-1 names (2026-12-09)

Void-Seed, FMMI and MonoMI now report "TLBX-1 Void-Seed / FMMI / MonoMI SMK37".
All four updater pages accept every TLBX-1 name (plus Melodee and SMK-37), so any
firmware can be installed over any other. Animate firmware unchanged (BUILD 5,
raw 9877b6a0…, portable d60922bc…); only its updater web files changed (cache
query ?v=names2). Ctrl+F5 the update page.

## Candidate: MIDI CLOCK + TRANSPORT, "BUILD 5" (2026-12-08)

Global Scale page adds **MIDI CLOCK** (INT / MIDI IN) and **TRANSPORT** (OFF / ON)
next to MIDI CHANNEL; incoming USB MIDI clock (24 ppqn) can drive the sequencer
step-for-tick and set TEMPO; Start / Continue / Stop drive play. Device settings,
persisted like POLYPHONY. Normal settings otherwise (diagnostics off, second
core and USB audio on). Reproducible; host suites pass, incl. a sync test (Start
waits for the first tick, 6 ticks per step at division 4, tempo from 928-sample
ticks ≈ 119 BPM, Stop / Continue, transport off ignores Start). Keyboard →
computer MIDI still parked.
Owner hardware report 2026-12-09: a 17½-minute jam, multiple recorded takes,
FL Studio sending clock and transport to the SMK-37 (Animate) and an Elektron
Syntakt; sync "damn near perfect", everything stayed in time.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (438064 bytes) | `9877b6a0bc1eddc48ddb191313beda79d2d97efcb4e347c4095f4c967e3b828f` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `d60922bcb000e767383c1ec8b75fae1605d12284848c296ffc6a5b3168af6546` |
| `Animate-SMK-37-Pro_982.fwsc` | `ba96da1f65cab2d581d70ac0376786e1a0a2aacf8da41a7c775cafd2a1a9cbaf` |
| `Animate-SMK-37_982.fwsc` | `e05f069c62d8a66c97bd57c22b717933f28a7cc8487d3d0723c808c06598f37a` |

## Candidate: normal "BUILD 4" (2026-12-08)

Everyday build after the parked USB MIDI out investigation: default settings
(USB diagnostics off, second core on, USB audio on, USB serviced by the 2 kHz
timer). Includes USB MIDI out code and the Global MIDI CHANNEL setting (Scale
page) from BUILD 3; keyboard -> computer MIDI still does not arrive (see
docs/USB_MIDI_OUT_INVESTIGATION.md). Home shows BUILD 4. Reproducible; host
suites pass. Not tested on hardware.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (437072 bytes) | `f45588ca9a3bd728eb6e71ef2db2fbcd3a7e03e5f32fef392b5e330568e31ee8` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `08667c6e45bde950295e326e9a5fa061053d8ac36fb3e20cf4cdee12f6c2fdb1` |
| `Animate-SMK-37-Pro_982.fwsc` | `8ee36e74da6102d8c62fa75177d3da06de63c57e0ce5c6db687c6f2ffc9cf535` |
| `Animate-SMK-37_982.fwsc` | `902b1805cb5e6dcbbb289ff113fb35c31a5152326fb3cf2bf6f5a0159c44bddd` |

## Diagnostic candidate: "BUILD 3F", USB polled from the main loop (2026-12-08)

3E (CPU1 off, USB audio off) still failed on Android and in FL Studio. 3F adds
`AF_USB_TIMER=0` (FELUCCA_UAC=0): USB is polled from the main loop like the RAM
updater instead of the 2 kHz TIMER5 interrupt. Built with `AF_USB_TIMER=0
AF_USB_DIAG=1 AF_DUAL_CORE=0 AF_USB_AUDIO=0`. Reproducible. Not tested on
hardware. See docs/USB_MIDI_OUT_INVESTIGATION.md. Temporary.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (430240 bytes) | `0fe4967511f386cb6caeb16bea3c9b71f5b0babcf39393e57cf8c0b4a86c9f31` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `b6fa608efd5ea671f90910e97c70ecdaf0002505927a9f22e547deb1df91a690` |
| `Animate-SMK-37-Pro_982.fwsc` | `51eb40aab66253523972d740198b635c48891da6a07f3c31deb88011e8c9c118` |
| `Animate-SMK-37_982.fwsc` | `0f0c5eee5889a0533567ec32f7cf08c47030fb195dfdaf94d7fefbc492b0737d` |

## Diagnostic candidate: "BUILD 3E", second core and USB audio off (2026-12-08)

BUILD 3D counters on the phone: ATTACHES 1, SIE DEAD 0, SUSPENDS 0, USB RESETS 8,
SETUPS 150, USB TX PKTS 6, TXCSR 03, RESENDS 843: the keyboard never leaves the
bus; the host resets it because EP1 IN data is never collected (same stuck
state as on Windows). Receive works, so the fault is the running firmware's
send side; the RAM updater (same usb.c, nothing else running) always delivers.
3E = 3D built with `AF_USB_DIAG=1 AF_DUAL_CORE=0 AF_USB_AUDIO=0`: closest to the
updater's conditions. MIDI-only USB (no Out/In audio devices); fewer voices.
Test: MIDI Scope on the phone (notes, no drops?) and FL Studio. Temporary.
Reproducible; host suites pass. Not tested on hardware.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (430048 bytes) | `28985970a3fbc2038434640e278e087946f6ad8080880faaae42614c345dd3c6` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `c9f56885f62971dde0d10825b17f3f5b4cc4db9aabb4fd1754bd930d9ebd64e1` |
| `Animate-SMK-37-Pro_982.fwsc` | `8511260dc9428e14d13ab8e3dc033f3605691a64ec3310fd0c3021c75b2faf52` |
| `Animate-SMK-37_982.fwsc` | `77f4ebf1a5a2dd2cee0abec8f4cda238a69f09f4335a17518d45a61925c39f2b` |

## Diagnostic candidate: "BUILD 3D", USB reconnect counters (2026-12-08)

BUILD 3 (USB MIDI out, MIDI CHANNEL) built with `AF_USB_DIAG=1`. Why: on Android
(MIDI Scope) the keyboard keeps running but drops off USB and re-appears as a new
device each time the MIDI port is opened; Windows never reads its MIDI output.
USB TX page now shows SUSPENDS, TX BLOCKED, TXCSR HEX, USB FRAME, RESENDS,
SIE DEAD, ATTACHES, SETUPS (TX DONE and byte rows removed). Test: open the port on
the phone once or twice, then photograph USB MIDI and USB TX. ATTACHES rising =
firmware reconnecting itself (SUSPENDS / SIE DEAD say why); only USB RESETS
rising = the host resets it. Reproducible; host suites (diag 0 and 1) pass. Not
tested on hardware. Temporary: replace with a normal build afterwards.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (438224 bytes) | `856a75dbe38f9d857639e13e9ce49d6987ba81d0d460c067c4a9828a3ea57d54` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `d4309ae2e7521adbfdabf7af13d1e8bfd9d905392efb793a291e783460b4e0ac` |
| `Animate-SMK-37-Pro_982.fwsc` | `027cc39cf50f4a31f775ae53ee16246ab17d17dcba082c6c992614fefbb35eee` |
| `Animate-SMK-37_982.fwsc` | `be48f2ef63597b07c60c536a1224b644e28cd5e68d2f832005ece783df2fcc29` |

## Candidate: USB MIDI out + MIDI CHANNEL, "BUILD 3" (2026-12-08)

Owner found FL Studio received nothing from the keys: Animate's own key
handling never sent USB MIDI (same in Void/FMMI/MonoMI). Now keys, pitch wheel,
mod wheel and sustain are sent on the Global **MIDI CHANNEL** (Scale page,
1–16, default 1, device setting persisted like POLYPHONY). Home shows BUILD 3.
Incoming MIDI stays omni. Reproducible; host suites pass (MIDI CHANNEL range,
default, restore, not a patch edit). Not tested on hardware. If keys still do
not arrive after a normal power-on but do after an update restart, that is the
parked Windows read problem, not this feature.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (437120 bytes) | `86fbbf3804a6ee85596db7bd6a9e9ba1c1a03cf39485ae66877ba59e53936e18` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `cfbe292b7c555dbe7c2a642008e3f46b23d01e164f0104f6acd433cc7ad0af2c` |
| `Animate-SMK-37-Pro_982.fwsc` | `e9d153f603c259b28b157f959cea3f3a9fefc3566dafa5edcb144ca540e3f678` |
| `Animate-SMK-37_982.fwsc` | `e7dbc5688e00be517b5dc265186a6a2926097e39bd316d7b6ce5fa962921b84f` |

## Candidate: Home build tag "BUILD 2" (2026-12-07)

Workflow test requested by the owner: Home shows a dim **BUILD 2** in the free
menu cell (right column, row 7) so the running build can be confirmed on the
screen. Label set by `AC_BUILD_TAG` in src/display.c. No sound, control, USB or
updater change; diagnostics off; USB audio on. Reproducible; host suites pass.
Owner hardware report 2026-12-07 22:27: installed with the default Start device
updater route; Home shows BUILD 2 as described.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (436128 bytes) | `bf7d6315b33244a0d32141bde6197aeadc77dfcc9e5a3f64c97b1dd186e52e3c` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `5b453fd372b8a0d9885f873de25c5ecc873af73646ab6989f68a28f58dbb2266` |
| `Animate-SMK-37-Pro_982.fwsc` | `b9c637799f459916179e72b632c1a6a6d4ce270e57b0f49fc13558ac49fe9e6c` |
| `Animate-SMK-37_982.fwsc` | `c369ae5cce5b8117ceb56ff603849278c66b3884033319d28603c214ed72efed` |

## Candidate: USB diagnostics off by default (2026-12-07)

Normal build of the TLBX-1 Animate SMK37 naming: `AF_USB_DIAG` (tools/build.py,
default 0) now controls the usb.c USB_DIAG counters and experimental re-arm and
the Global USB MIDI / USB TX pages (6 Global pages; 8 with `AF_USB_DIAG=1`).
USB audio on. Updater raw MIDI logging is off unless the page is opened with
`?rawlog` (update.html?rawlog). Updater route: Start device updater (default).
Reproducible; host suites, control test (diag 0 and 1) and updater tests pass.
Not tested on hardware.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (436112 bytes) | `48b9c0f02889d21002e959ac85f8d4ebcf45114d357499a066780f1d117f2ddb` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `be737126c74fa2ca4f92d4a3d96ba66274cb73e296969ea65918592eef5d9052` |
| `Animate-SMK-37-Pro_982.fwsc` | `919c12464ecff01980d4720f5c6aa3fe542593e3b13c191b1c6cfa80eff84c25` |
| `Animate-SMK-37_982.fwsc` | `0cb992fd20ecaa848e1a4cb8b074e94ae53931d5b31ccf0cc9e21f6e797d11ad` |

## Candidate: USB names "TLBX-1 Animate SMK37", diagnostics kept (2026-12-07)

The keyboard no longer presents as "Melodee". USB strings are generated by
tools/build.py (gen/smk37_usb_strings.h, hooked into usb.c via
USB_STRINGS_OVERRIDE): manufacturer "MMI Studios"; product
"TLBX-1 Animate SMK37"; audio interfaces "TLBX-1 Animate SMK37 Out" / "In";
RAM updater "TLBX-1 Animate SMK37 Update". USB IDs unchanged (1209:0001 app,
1209:0002 updater), so Windows matches by VID/PID; the new names show after the
old device entries are removed. USB audio on (default build), USB MIDI and
USB TX diagnostic pages and the USB_DIAG re-arm kept. The updater accepts both
the new names and the old "Melodee" names (older installed firmware/loader).
Binary checked: no "Melodee" or "Ellic Studio" strings remain in the app or
loader. Reproducible; host suites pass. Not tested on hardware.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (436704 bytes) | `9fc3a2ac89dcd4c81cdb1d1689ac3485ab67a6f42e8117b442261fa6a1125b68` |
| RAM updater (loader) | `7b52a370686e76e6b2d9d4314c97b7d77ce1fd3417e18c91ea37e753fc25f804` |
| `animate-update.bin` | `5ac3d9a38941574cfcd0015f635a461dd341bd2b14b143dedd1c52dc4acca1b3` |
| `Animate-SMK-37-Pro_982.fwsc` | `7d7d6ddf1e6f122e72d7452c3a7e4433e077e82ffd753855195680cad546f975` |
| `Animate-SMK-37_982.fwsc` | `5eabe68ccce331c1a2f65f7ff3735cec531ee05ce4b62ad022337a986ed9de65` |

## Diagnostic candidate: USB TX details, MIDI only (2026-12-07)

MIDI-only diagnostic build (`AF_USB_AUDIO=0`) with a second read-only Global page,
**USB TX** (GLOBE, Left twice): EP1 IN completions reported by the USB hardware
(TX DONE), polls blocked by an uncollected packet (TX BLOCKED), last TXCSR1 (hex),
USB frame number (changes while the host's 1 ms frames run), experimental
re-arms after ~100 ms uncollected (RESENDS) and the first nine bytes of the last
packet handed to the USB hardware. A correct identity reply starts 04 F0 00 32 04
45 58 01 04. USB MIDI counters are Left three times; Overload still Left once.
The experimental re-arm only runs in this diagnostic build (usb.c USB_DIAG).
Not tested on hardware.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (429856 bytes) | `830c53662e91d7dfa72cdfa0a79905ae7c5532ee001ff73219ba5ab8bacf0152` |
| `animate-update.bin` | `1f13298acea4db5cac932877ca9cbd8b4f6e2662b7d36d007c116d77e1b6a185` |
| `Animate-SMK-37-Pro_982.fwsc` | `d8e7e3a9537fcef0b233fe301c039ddfa5d2244c8d0160c6598c8d55d4a1ee30` |
| `Animate-SMK-37_982.fwsc` | `3ec4abf4db5872361995403c0a8ce594ddf1b10b791145bb8f79e5b59743e8aa` |

## Diagnostic candidate: USB MIDI only, no USB audio (2026-12-07)

The USB MIDI counter build below with USB audio compiled out
(`AF_USB_AUDIO=0 python3 tools/build.py smk`): the keyboard enumerates as a
MIDI-only USB device like the RAM updater, without "Melodee Out/In". Purpose:
the counters showed every identity query received and answered, but only one
USB MIDI packet ever sent (TX WAITING 64): test whether the MIDI + audio composite
is why Windows never collects the reply. Temporary; reinstall a normal build
(AF_USB_AUDIO unset) to get USB audio back. Not tested on hardware.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (429152 bytes) | `651967b4cc561b01494b25675ac4ef87bce058d20d5c2a85e2183e72f2db7c49` |
| `animate-update.bin` | `ccf4da1ab4039ec7c4b4569edc69ccc2911fb783554bd07879c0c7ef4cf61085` |
| `Animate-SMK-37-Pro_982.fwsc` | `c742b1c2c3ca99dcf69968e1f515c9f402a80866675bd0a97eae5ab1204b6909` |
| `Animate-SMK-37_982.fwsc` | `837ca19336a5047925555fa847767d0ad456128bee937771c66e1fe28d6403d5` |

## Diagnostic candidate: USB MIDI counters (2026-12-06)

Same sound and controls as the finer-release-fader candidate below, plus a
read-only Global **USB MIDI** page (GLOBE, Left twice) counting USB MIDI packets
in/out, SysEx messages taken, identity queries matched and replies queued or
refused. Purpose: find where the running firmware's identity reply stops. Global
pages are now Audio, Timing, Engine, Scale, Chord, USB MIDI, Overload (Overload is
still Left once from Audio). Install with the updater's device-updater fallback.
Not tested on hardware.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (435872 bytes) | `33c1220236fc71fe1fd78fab237ebc9939998be4fce6dbfb12ede67712890e9f` |
| `animate-update.bin` | `6ed052a8c7addafd35ef0f19096d1860062fdb4ffd33e43609c8629f1abee47a` |
| `Animate-SMK-37-Pro_982.fwsc` | `12c9d2ac38c0dcd53caaa9947f8b1fcd98e085a30e2ae11c497cd650717c6ce5` |
| `Animate-SMK-37_982.fwsc` | `dbc6a97951e88de9edeb9f0c6340964195e340a63193d248eb3ee7ca4189b8f8` |

## Previous candidate: finer release fader (2026-12-04)

Release fader now uses 10 × (position / 127)^3 seconds, retaining 0–10 s
while allocating more travel to short tails. Positions 16/32/64/96/127 select
approximately 0.020/0.160/1.280/4.319/10 seconds. Attack/decay/sustain mappings,
saved seconds, envelope DSP, FX and limiter behavior are unchanged.

Native tests checked all 128 positions for monotonicity and slot isolation,
unchanged ADS mappings, patch precision and full-sustain voice-release timing
(within 3 ms). Full runtime/audio regression suite, SMK/WASM builds, WASM fader
check and package integrity tests passed. No flashing or hardware-feel acceptance.
Known filter-mode display/audio discrepancy remains unresolved; mode cycling
restored independent filtering in the owner's test. This release does not fix it.

Use `http://127.0.0.1:8797/tlbx-loader` → Animate. Files are in `build/smk/`.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (435504 bytes) | `70261c7c63e49210fcf13ea745b820668b13ddea71991e0c0f0b1808979177f3` |
| `animate-update.bin` | `2bd26ce3720b17bf9996053473f659192569296b53159025f41f3aeb271b6c6d` |
| `Animate-SMK-37-Pro_982.fwsc` | `902800ff3513b9771e4350d9162377c68ae54a5cccf87cbf4dfb75f0cb0af1a0` |
| `Animate-SMK-37_982.fwsc` | `ee59ffcbc5483d301bd0ba616534d8722dd37dd5d3a6fe082f50fe279756d88a` |

Next: owner checks short-release fader feel. Other slots' envelopes and shared
delay/reverb can continue sounding after the edited slot's release ends.

## Previous candidate: switchable limiter and output headroom (2026-12-04)

GLOBE → Audio K3 switches the stereo-linked limiter On/Off; the following row
shows instantaneous linear gain reduction in percent. Limiter defaults On.
Output is 6 dB lower than the preceding build, independent of bypass; the
final soft clipper remains. Format 5 stores the limiter choice in patches and
browser projects; formats 1–4 load with it On. Older builds cannot load v5.

Native limiter tests reproduce linked ducking and verify bypass leaves the
quiet channel unchanged. Runtime, control/display, reference audio, parallel
render, patch/project roundtrip, v1–v4 browser migration, SMK/WASM build and
packaging checks passed. A 22-preset, eight-held-note WASM probe remained bounded
(highest peak -4.40 dBFS with limiting On); several presets still engaged the
limiter, up to 59.8% sampled reduction. Extra attenuation does not guarantee
every edited patch stays below threshold. No flashing or hardware acceptance.

Use `http://127.0.0.1:8797/tlbx-loader`, choosing Animate, or audition at
`http://127.0.0.1:8797/animate/`. Files are in this repository's `build/smk/`.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (435488 bytes) | `fb69d3be78e3b7fc96dd6d9e0e37694c3f43ec039879e2a72704a08bbe2e38ce` |
| `animate-update.bin` | `2eaeb44fe8ba488b2d1316980ea1541165b5014450d887a2cc34c3d9c3079b67` |
| `Animate-SMK-37-Pro_982.fwsc` | `00c60575ab801952109f7d9f1a451ef89e2d79f245b9f087e9aeed10d2af56f3` |
| `Animate-SMK-37_982.fwsc` | `7b3555b8feadbc8961c246d84b79b23efb02ae748b81ce46a855c62545759eec` |

Next: compare the owner's sustained-slot patch with limiting On/Off and verify
the quieter hardware output. Very hot bypassed mixes can still soft-saturate.

## Previous candidate: coarse/fine slot LFO rate (2026-12-04)

K3 on SLOT LFO now changes rate by 0.1 Hz per step; hold Shift for 0.01 Hz.
The page remains visible with an LFO FINE heading. Other LFO controls retain
their existing steps. No synthesis, output gain or saved-format change.

Native runtime/audio comparisons, control/display checks, SMK/WASM builds and
package integrity/rejection checks passed. This refinement has not been flashed
or checked on hardware. The owner reported loading the preceding LFO package
successfully; detailed modulation/headroom acceptance remains separate.

Use the shared loader at `http://127.0.0.1:8797/tlbx-loader`, choosing Animate.
Files below are in this repository's `build/smk/` directory.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (435188 bytes) | `fdf918d4da69f9c7fd9ca82004f50f58a8e1035dbc119609c79c2a3720e70b15` |
| `animate-update.bin` | `d4b4457eac965431d7d73333725385a0aec88d0a18aba957f3ef9fb10673aad2` |
| `Animate-SMK-37-Pro_982.fwsc` | `c221ab3cb1ac998ec3b08a62bf6ac8e5aa88d45d1b14d1707199576d44e9ec31` |
| `Animate-SMK-37_982.fwsc` | `3e82cf8ed7b2fb9f247fe17c611cadbfb4eb6ea2997361ac53a5add4ecfcbd49` |

Next: check normal/fine encoder feel on hardware while retaining existing
hundredth-Hz settings and playing notes.

## Previous candidate: targetable slot LFOs (2026-12-04)

One LFO per A–D slot, targeting its twenty logical controls, including PAN and
the four loaded SOURCE registers. Shift + PARA then Left opens SLOT LFO; pads
1–4 select the slot, K1 target, K4 depth. Full mapping: [CONTROLS.md](CONTROLS.md).
Depth defaults off. Patch/project format 4 saves all four configurations and
loads formats 1–3 with the new LFOs disabled. Older firmware cannot read newly
saved format-4 patches/projects. No flash-storage layout or loader change.

Built and packaged offline; not flashed or hardware-accepted. Native runtime,
slot-LFO, control/display, dual-core equality and reference spectral checks
passed. The rebuilt WASM passed browser audio/project roundtrip and old-format
migration checks; packaging integrity/rejection tests passed. These do not
measure SMK CPU headroom or physical output.

Files are in `build/smk/` under this repository. Existing custom firmware uses
`animate-update.bin` through `http://127.0.0.1:8795/web/update.html` when the server
serves this repository's root. A running server was not started by this change.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (435028 bytes) | `dee5c473f9fb11356c27915447a44bd11e28eae195e328268ced13c9285758c4` |
| `animate-update.bin` | `fce6ad02713d16733cb5e67f06473756309b7c65d02302113d000f57ce97fcec` |
| `Animate-SMK-37-Pro_982.fwsc` | `00e824149374ec2cfe6299dfef8ca18414cf505a4fc6cd6b9ddcd650ad32c9ca` |
| `Animate-SMK-37_982.fwsc` | `937860687f717751a606bf48d742bd99322e60d2127ffc51d145ce7c78a96fdc` |

Next hardware checks: pan sweep, independent rates/phases on four slots, held
chords while adjusting targets, AUDIO %/LATE/CPU1 counters, and patch save/reload.
Filter modulation can cost more than pan/level. Discrete targets deliberately
switch rather than crossfade. Existing master attenuation and disabled automatic
voice shedding are unchanged.

## Installed: quieter output, polyphony 1–8 default 4 (2026-11-29)

Builds on the per-voice filter-mode candidate below. The master mix is 6 dB
lower before the output limiter. Host probes of the sixteen factory sequences
at 8 voices now peak between about −17 and −8 dBFS with the limiter idle;
before, several sat on the limiter (the Animate preset CLAV FUNK: 84% of samples). That preset's
track level drops from 127 to 100 (127 is about +13 dB on the level curve).
POLYPHONY now ranges 1–8 (default 4); remembered values, patches and sessions
that ask for more than 8 load as 8. Guard stays off. Installed on the owner's
SMK-37 Pro on 2026-11-30; the owner reports it performs well.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (433348 bytes) | `47a711f6e91e13094ded786b6c963ed29e7798e57b64313a2bd66c2faebaf81e` |
| `animate-update.bin` | `dd34b507917a397b2541d722ba02baf90aced3e5900b73f2670c1a0cc62a7fd8` |
| `Animate-SMK-37-Pro_982.fwsc` | `ffa4234b66f22e5dac47fd58e826cba0473d1bab33616b7b585b9eb55f4cf4ce` |
| `Animate-SMK-37_982.fwsc` | `3093f988b2be64e0e86372c8baf2d25c39311565f9d6972e26193e550b93258a` |

## Historical candidate: slower scanner, silent-slot skip, per-voice filter mode (2026-11-29)

Includes the slower scanner of the previous candidate (untested on hardware), and:
slots quieter than about −72 dB for a whole block are no longer rendered
(original sounds unchanged; exact audio fixtures pass), and GLOBAL Scale page
**FILTER MODE** (SLOT default / VOICE). Patches are now version 3 and sessions
version 3; older ones load in SLOT mode. Guard stays off.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (433332 bytes) | `e2a685d46962b2f6d2df896bc21ddb263c7ba124a562269892fdd2bd3e8b4077` |
| `animate-update.bin` | `817c0867279c16b9790ef1cbe04563eea0155bc1676ccee66b13e2e6bbadee25` |
| `Animate-SMK-37-Pro_982.fwsc` | `55f2591883fb4355bb2bfdb51c8d5e30207376adbe4c8367ecc12e5dd37418c7` |
| `Animate-SMK-37_982.fwsc` | `faac65c4397f200e6ba49c1445a652560c2fd63c5831fbda5b0dc6b6181a865b` |

## Latest prepared candidate: slower scanner for audio headroom (2026-11-10)

Same as the wave-bank build (`9788f87a…`) except the key/pad scanner runs at a
quarter of its former interrupt rate (SPI divider 23 instead of 5, key debounce
3 frames instead of 10, about 0.8 ms either way). On the overload capture the
scanner used 1125 µs of each 2902 µs audio buffer. Key velocity is time-based and
matched within 1 in simulation; pads may read slightly harder. Guard stays off.
Not yet tested on hardware.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (433028 bytes) | `251b1af3a11f922aa96255bfb0dbff197a2f426513b8093bb3a5ec571bd7ceb9` |
| `animate-update.bin` | `7488a6c8574014d62c15e120c93980b9812c1ae7a8fd5aba41c25060ffbd5f21` |
| `Animate-SMK-37-Pro_982.fwsc` | `31755b41bb748c206684b6d15b42924a5d824f7b61b068cb712967d46fcd317f` |
| `Animate-SMK-37_982.fwsc` | `9e896f45938c397d03c9ff33acd25bd2b3f61d8ff01e503318d085cd842cb08f` |

## Latest prepared candidate: wave bank and factory sequences (2026-11-07)

Builds on the remembered-polyphony candidate. Adds the 289-wave bank (K1 browses
it per slot), sixteen factory sounds with sequences, wave registers in patches
and sessions (older ones load with the original four waves), and fixes patch and
session validation that rejected polyphony other than 8 or 16. Original sounds
and their audio are unchanged (all exact runtime fixtures pass). Application
433028 bytes of the 581564-byte slot; SRAM +688 bytes, arena unchanged (159328).

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (433028 bytes) | `646b924bcde11839d9fea759065816c40aa2c3e4a128b9bd03cf8f2c3d5779e6` |
| `animate-update.bin` | `9788f87a550247c53a0e12abe94dd67171e1da35106fb28cc04be33ef4fcefde` |
| `Animate-SMK-37-Pro_982.fwsc` | `290a37ca958a9d29449a70d36bd40d82db0e65b68c601d1b4d333d5ed6b82521` |
| `Animate-SMK-37_982.fwsc` | `d9c74e45e2032c1f23ea37044926be6c65042817ce1d0d2e458eb428d5c34b46` |

## Latest prepared candidate: remembered polyphony 1–16 (2026-11-07)

Same as the owner-accepted unified-kernel build (`eef8b8f4…`), plus GLOBE Audio
POLYPHONY adjustable from 1 to 16 in steps of one (default 8), changing only while
no voice is sounding. The value is stored as a 16-byte record after the ownership
header in the storage marker sector and restored at power-on; this needs owned
on-device patch storage. Patch slots are not touched. After 240 changes the
marker sector is erased and its header rewritten first; power loss in that brief
window would leave storage unowned (patch data stays in place).

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (142772 bytes) | `1776b7c016d29db4fb44617ef47471bb9e04e7b27d0fc4715fd67eacc78b5d90` |
| `animate-update.bin` | `ae71f8486fe1225993f78239d20c0147fea79505eaa005a450980fc5f3a9cc36` |
| `Animate-SMK-37-Pro_982.fwsc` | `d0285d5a91cd1a747f0b242adeee8bced1514374c2fae4ebcb33e57ba64f4381` |
| `Animate-SMK-37_982.fwsc` | `d4184e301cc9bd5095e59d6bf27954ad59d57935105a864d29de374f9a38b2a3` |

## Latest prepared candidate: unified voice kernel with parallel voices (2026-11-07)

Replaces the per-sample Animate renderer and its separate edited-control path
with one block-rate kernel. CPU0 and CPU1 now render voices in parallel, as
Melodee's Prophet does, and editing a control no longer switches voices to a
more expensive path. Sound is near-identical rather than bit-identical (owner
decision; see SOUND_CONTRACT.md). Measured against the reference renderer: 49.6–72.8 dB
SNR, ≤ 0.10 dB spectral difference, preset energy within 0.024% of the donor.
Includes the SRAM table placement and SCAN IRQS readout from the previous
candidate; the guard remains disabled.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (142020 bytes) | `3f2ba7aaec6a1c9bc68704f26feaecb90ce6f36fdb20743b21e3b736713bce70` |
| `animate-update.bin` | `eef8b8f46c99d4c5fdcfe178fc62fbb8eb4d4d3c23b673746d688134df570a02` |
| `Animate-SMK-37-Pro_982.fwsc` | `c7f8ba1d54ec93269aec532e2e54ad5f365feb6d56a70fd496a3ac7cdbaab908` |
| `Animate-SMK-37_982.fwsc` | `29a245f96cf7ca02e354b8608101fbd5ffc7f71143e489c715deae5bb6d23730` |

Hardware polyphony is unmeasured. After installing, check GLOBE → Right twice
(Engine): CPU1 ONLINE should be 1 and CPU1 VOICES should rise while playing
chords. If notes still fail, photograph OVERLOAD (GLOBE → Left).

## Latest prepared candidate: scanner/audio data in SRAM (2026-11-07)

Builds on the installed slot-edit repair (`b0954d16…` portable); guard still
disabled. Measured trigger captures showed scanner time of 1032–1163 µs per
2902 µs buffer at two voices, and 148 µs idle versus 652 µs with notes held.
Every constant table the scanner, audio, USB and CPU1 render paths read (key
contact map, scan-select words, pad/encoder/mux maps, wavetables, SINE, PITCH_OCT,
TANH, LFO/level/filter tables, `DIV_DEN`, …; 12276 bytes) is now copied to SRAM at
boot. Previously all of it was flash `.rodata` behind the XIP data cache, shared
by both cores while voices render. The CPU1 block handoff (`af_render_job_run`,
`audio_worker_join/submit`) and small per-block helpers
(`bridge_filter_coefficients`, `spread_sum`, `tune_cache_update`,
`af_voice_count`) moved into the SRAM code window, which grew 44→48 KiB. The audio
arena is 159328 bytes, above its 155648 minimum. No source logic changed; the
build adds `-fdata-sections` and linker placement only. The OVERLOAD page's last
row is now **SCAN IRQS**, the scanner interrupt count during the captured buffer,
separating interrupt rate from per-interrupt cost.

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` (140356 bytes) | `2ff31e8bbe87e1068b54ace2890a7f6524f5661a40d52294eab4aef01c34b777` |
| `animate-update.bin` | `dfb2b9b224ef3bb5e326b2f581ad263ae0bfe26ba9bae2292affe3941b2d14e1` |
| `Animate-SMK-37-Pro_982.fwsc` | `b2eca5e0510c28b581191652924bc0f7eb00175f127579f518e7b75072e32013` |
| `Animate-SMK-37_982.fwsc` | `50b69c8d3b2611f1f6453616695261f78d414070666aa62d8d317d260e1b1365` |

Hardware effect is unmeasured. The contention explanation is an inference from
the idle/held scanner difference, not a measured cause. The recovery wrapper
is still pinned to an older package. Install through the 8795 page's explicit
loader entry (the owner-verified route for `b0954d16…`).

## Latest prepared repair: restored slot values clear edit flags

The current `build/smk` files now contain an uninstalled follow-up to the
guard-disabled build described below. Slot edits restored exactly to native
values clear their extension flags. Automatic shedding remains disabled.
Runtime regressions, hardware build and packaging passed; hardware behavior is
unverified and the cost of genuinely extended settings remains unresolved.

- Raw application: `6bab5c3583ce8226d49e8681e1f4a813108cb1f5c3bf1a2e172ca9fe96f38410`
- Portable: `b0954d166d5703dd5b04698f8c2bd6a5e429457c45f794d7073f67d54247019f`
- Pro `.fwsc`: `bde466c94226cf7637aa9e21f28ff46fb6869f8d08ee98331a005617efdfe69f`

The recovery wrapper still pins the previous installed package; it intentionally
rejects this newer candidate until its installation is selected.

## Current comparison build: automatic overload shedding disabled

The owner requested this experiment after two notes worked but additional notes
and live edits degraded polyphony. The original guard is preserved unchanged in
`vendor/melodee/firmware/src/smk37_audio_budget.h`; the active
adapter uses `src/audio_budget_monitor.h` instead. Overload capture and late-buffer
diagnostics remain, but they no longer remove voices. SHED VOICES should stay zero.
Output limiting and CPU1 fault handling are unchanged. Actual missed audio
deadlines may still glitch; this experiment does not establish a performance fix.

Previous candidate (installed and device-CRC verified November 7,
17:20; hardware sound comparison pending):

| File | SHA-256 |
| --- | --- |
| `animate-candidate.bin` | `83e8c717dc5429b1134cf8db2639b9e4f9543a18e9489a6bc68fe82e89365ecd` |
| `animate-update.bin` | `f45e9cdc1007527b24e5c53fe39fb42316d8546391f391c10dbbd82f8881d50e` |
| `Animate-SMK-37-Pro_982.fwsc` | `fcbf8adc2615cb5accdc24065a2f41cc95a9d77913a360f05a38b2fb20968b4c` |
| `Animate-SMK-37_982.fwsc` | `0fae79374f3d89fa4d448e127bac562281433bac3681e84ea539f3ef04faa455` |

Focused no-shedding regression, SMK compilation and package checks passed.
The recovery-install script is pinned to the guard-disabled Pro package above.
USB identity replies still fail on the installed candidate; use the recovery
route for this device, not repeated browser discovery attempts.
The hashes later in this document identify the previous, now-installed build.

Earlier Animate 982 builds booted on the owner's SMK-37 Pro but failed polyphony
and note-continuity acceptance. The owner selected this custom-UI firmware again
on November 7 as the active repair target. Returning to it is not an audio fix.
Compiling and packaging do not establish sound, CPU
headroom, USB behavior or recovery on the physical device.

## Updating from Melodee 980 or our custom 981/982 firmware

### Default route: device updater first (2026-12-07)

Owner decision: the device-updater route is the default, because on the owner's
Windows PC the running firmware's identity reply is not collected after a cold
power-on (USB TX page: TXCSR 03, reply re-armed hundreds of times, never read;
same USB code as original melodee-smk). Root cause is parked, not solved.
The updater's own replies arrive reliably.

1. Hard-refresh http://127.0.0.1:8795/web/update.html (Edge or Chrome, one window
   only) and select `animate-update.bin`.
2. Save any sound you need, then tick the saved-state confirmation.
3. Click **Start device updater**. The page picks the single visible
   TLBX-1 Animate SMK37 / Melodee / SMK-37 output by itself (several → it stops
   and asks you to choose under **Other options**), sends the updater request
   and waits for **Verified ota-SMK-37_…**. If the updater is already running
   (an "… Update" port is visible), it only checks it and sends nothing. This
   stops sound and discards unsaved edits; it sends no firmware payload.
4. Click **Install / resume Animate 982**.

If the loader does not reply, programming stays disabled. Preserve the log;
the recovery route remains available. Do not bypass loader verification.
**Connect and check** remains under **Other options** as a diagnostic of the
running firmware's identity reply.

The older notes below describe the identity-first workflow.

Use http://127.0.0.1:8795/web/update.html in Chrome or Edge. Close M-UPGRADE and
other MIDI applications, keep the controller powered and connected, select
`build/smk/animate-update.bin`, then Connect and check. After the loader is
identified, tick the confirmation and choose Install / resume. The same flow
handles normal `SMK-37_980` / `SMK-37_981` / `SMK-37_982` and their
already-active `ota-SMK-37` loader identities.
Do not give this loader either .fwsc variant: it expects the portable format.

Owner's M-UPGRADE attempt transferred1024 header bytes, then the loader reported
SMKU code2 with writing=false (header/profile rejection). No application erase
or programming had begun in that attempt. Changing the wrapper model name fixed
only the initial model check, not the protocol mismatch. The local updater uses
the existing SMK transport and verifies the exact reviewed portable package.
Browser file-validation/gating passed without MIDI access; actual installation
through this page was subsequently reported by the owner; this new candidate's
physical performance remains unverified.

The offline build outputs are in `build/smk/`:

- `Animate-SMK-37-Pro_982.fwsc`: Pro-model package for the official M-UPGRADE
  workflow, reconstructed from the exact official Pro016 container.
- `Animate-SMK-37_982.fwsc`: same payload, labelled for an SMK-37 Pro already
  reporting generic `SMK-37`. This wrapper is not compatible with our981 portable
  RAM loader; use the browser flow above. It remains an offline packaging artifact,
  not a validated custom-firmware installation route.
- `animate-update.bin`: generic `SMK-37_982` portable packet for a compatible
  custom RAM-loader updater. It is not an M-UPGRADE file.
- `animate-candidate.bin`: raw linked application; do not give this to the
  official updater.
- `manifest.json` and `package-report.json`: byte counts, SHA-256 hashes and
  memory/package evidence for the generated files.

Reviewed scanner-overhead build (2026-11-07), still identified as982:

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `Animate-SMK-37-Pro_982.fwsc` | 705252 | `8cdf7800abf107fbd9a562938187d54092efd5b990c33cc9f2fc1b02126e0bf9` |
| `Animate-SMK-37_982.fwsc` | 705252 | `545dd5b7801d629b5b7539dc42bd1ffed0084bbab578c81bd8a49802174a0fca` |
| `animate-update.bin` | 627712 | `9ca291f172b3f42723c83c95ef049539a8126fa7a2a3179dbcbc4e0bf10ebb1f` |
| `animate-candidate.bin` | 140396 | `9728be6593d5cf439ef3df2f44778b58efc6da1c3dc3ed171039dbad64ae4f28` |

This candidate uses CPU1 for complete audio blocks while CPU0 handles input/USB
interrupts. After boot, GLOBE → Right twice → Engine shows CPU1 ONLINE (expected
1), CPU1 BLOCKS (increasing) and CPU1 TIMEOUTS (expected 0). Host audio equivalence,
worker failure handling, hardware compilation and package checks passed; physical
polyphony and deadline improvement remain unverified. Test a held chord and source
changes; if clicking remains, record these counters plus GLOBE Overload. RENDER US
now includes CPU0 waiting for CPU1, excluding CPU0 interrupts; it is not CPU1's
exclusive DSP time. TOTAL US still measures the full audio deadline.

The preceding CPU1-held build (`44b8b799…`) still failed on hardware. This build
adds a frozen first-trigger capture under **GLOBE → Left → Overload**. Reboot,
play the failing held chord, then photograph that page. It records stages and
voice count before removal rather than the average after voices have disappeared.
The captured two-voice failure measured3092us total,1876us render,1163us scanner,
14us USB and38us other, with2466us guard limit. This build removes unused
scanner diagnostic histories and compiles board services at O2. It
also uses cached button-light masks, eliminating a 19-indicator calculation
on every other SPI transfer. All524288 combinations passed equivalence checks.
The preceding scanner-cleanup build still failed (2916us total,1032us scanner).
Fast-code SRAM
is44KiB, with163424bytes audio arena (152KiB minimum preserved). Gain, synthesis,
scan cadence and guard policy are unchanged. Physical improvement is unverified.
CPU1 remains parked; Animate submits no CPU1 work.

The SRAM/splash candidate (`10245156…` portable) still dropped a second held note:
the overload guard sheds the newer voice when two halves exceed 85%. This build
removes every hardware divide from the per-sample voice loops (about thirty per
sample and voice), bit-identically, on top of the earlier change. That change moves every per-block audio routine and the audio, scanner and USB
interrupt bodies from flash execute-in-place into SRAM. That removes flash
instruction-cache misses from the audio deadline. It is a targeted, unmeasured
change: confirm on hardware with GLOBE → Right (RENDER US, IRQ US, OTHER US,
SHED VOICES) and GLOBE Audio (AUDIO %, VOICES, LATE BUFFERS) under held chords.
It also adds the boot splash and restyled screens.

The complete SMK link and synthetic updater/packaging tests passed. Packaging
verified protected-byte reconstruction and rejected altered stock/candidate
data, wrong identities/versions and truncation. No physical device was accessed.
This package includes Home, guarded patch navigation and on-device sound-patch
storage. Navigation checks preserve
the patch values and edit masks; the six reference audio fixtures remain exact.
This build reuses the shared Melodee voice lifecycle and graceful overload policy,
caches unchanged extended-control coefficients and moves visual preparation out
of the audio IRQ. Renderers/helpers now execute in reserved DSP SRAM with
throughput-optimized compilation and exact, cheaper wavetable lookup arithmetic.
Its physical16-voice capacity is not established. First assess
plain held chords and live source changes, then edited/modulated patches; watch
active voices and whether late-buffer/shedding counts continue rising.

Use the official Pro016 firmware as the stock baseline. Keep the stock Pro016
file available. A Pro running our981 custom firmware uses the portable browser
flow above. Offline checks prove the two .fwsc files differ only in wrapper identity
bytes, but neither is the format expected by that custom loader.
The generic application identity can
make M-UPGRADE time out after the controller reboots; a timeout by itself does
not identify what is running. Read the device identity again before retrying.
Do not repeatedly start another write while an update remains in progress.

The custom packet requires an already compatible updater/loader. Merely naming
it `.bin` does not make it acceptable to a stock firmware or arbitrary uploader.
No automatic install, USB connection or flashing is performed by the build or
packaging tools. An interrupted application write can require a hardware
recovery adapter; a software-only recovery guarantee is not available.

Current hardware-specific limits:

- Sixteen on-device sound-patch slots save all four slots, modulation, effects
  and musical settings. Sequence/step locks remain in browser project exports.
  No storage area is erased or claimed on boot.
- USB audio capture carries master L/R in channels 1–2; channels 3–4 are zero.
  TRS MIDI is not connected in this board entry.
- Parameter-rich audio performance and full-scope live randomization have not
  been measured on the physical MCU. Randomization is processed incrementally
  while audio continues, rather than performing a large interrupt-stack copy.
- Physical controls, display responsiveness, audio level and update/recovery
  behavior still require hardware acceptance. The earlier 981 boot result does
  not validate this replacement application.

See [hardware build details](HARDWARE_BUILD.md) for memory and validation scope.

## First on-device patch save

A confirmed Save can claim storage only if all 135168 bytes reserved for patch
slots and their ownership marker are erased. The official Pro016 update file
does not include this area, so its contents cannot be inferred from that file.
If Save reports a storage error on an uninitialized device, open
`web/provision.html` on the same local server as the simulator.

1. Explicitly allow MIDI access, select the SMK ports and read storage status.
2. Read and download the complete backup. Keep it outside the temporary download
   area. Select the saved file in the utility; every byte must match the backup.
3. Type `ERASE` and press **Initialize patch storage** only if you intend to erase
   existing data in the dedicated patch area. Keep the controller connected and
   wait for the verified result; the utility allows up to 60 seconds.
4. Return to Home on the controller and save a user patch.

The device requires the complete backup, matching nonce/CRC and an unchanged
fresh reread before provisioning. It erases only `0x9d000..0xbd000` and the
ownership sector `0xfe000..0xff000`. Calibration, app, boot and all other sectors
remain outside the write policy. Patch replacements commit the new header last,
preserving the previous verified copy if a replacement is interrupted.

Audio pauses during storage operations; initialization may take several seconds.
Actual hardware timing and power-loss recovery remain untested. The included C
protocol tests use simulated flash; the browser tests use a mock device. No
controller was connected or provisioned during development. The backup utility
does not yet provide a one-click restoration operation; retain its raw backup.
