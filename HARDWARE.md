# Which plugin drives which laptop

What each plugin needs, on which boards its driver works, and what people report. Read from the drivers' source code and
their issue trackers in December 2026 (Linux 7.3, 7.4 and the code for the next one). **Listed means that the driver
supports it, not that somebody tried Solwind on it:** what was tried is in the [README](README.md).

Your board: `cat /sys/class/dmi/id/board_name`. What fits this laptop: `solwind plugins`.

| Laptop | Fans | Keyboard light |
|---|---|---|
| HP Victus, OMEN | [`HP/hp-wmi-fan`](#hp-fans) on the boards below, else NBFC | [`HP/hp-wmi-keyboard`](#hp-keyboard-lights) and its two siblings |
| ASUS ROG, TUF | [`ASUS/asus-fan-curve`](#asus-fans) | brightness: your desktop already does it. RGB: [`ASUS/asus-tuf-keyboard`](#asus-tuf-keyboard-color) on TUF, else [OpenRGB](#openrgb) or asusctl |
| Lenovo Legion, LOQ | [`Lenovo/lenovo-wmi-fan`](#lenovo-fans) | RGB: [OpenRGB](#openrgb) |
| Alienware, Dell G | [`Alienware/alienware-fan-boost`](#alienware-and-dell-g-fans) | RGB: [OpenRGB](#openrgb) |
| MSI | [`MSI/msi-fan`](#msi) (max fan only) | [`MSI/msi-ec-keyboard`](#msi); RGB: [`MSI/msi-steelseries-keyboard`](#msi) on the Raider A18 HX, else [OpenRGB](#openrgb) |
| Monster (Turkey) | [which body yours is](#monster) | [which body yours is](#monster) |
| Other Clevo and Uniwill bodies (TUXEDO, XMG and others) | [`Clevo/tuxedo-io-fan`](#clevo-fans), Clevo bodies only | [`Clevo/...`, `Uniwill/...`, `TUXEDO/...`](#clevo-uniwill-and-tuxedo-keyboard-lights), else [OpenRGB](#openrgb) |
| Casper Excalibur | | [`Casper/excalibur-keyboard`](#casper-excalibur) |
| Acer Nitro, Predator | [`Acer/acer-wmi-fan`](#acer-fans) on the models below, else NBFC | Nitro: [OpenRGB](#openrgb) |
| Other Acer, older ASUS, HP, Lenovo and others | [`NBFC/nbfc`](#nbfc) with a config for the model | |

## HP fans

`HP/hp-wmi-fan` needs the hp-wmi driver's `pwm1` and `pwm2`. The official kernel has them since Linux 7.3 (7.0 to 7.2 have
only `pwm1`: the plugin doesn't fit), and the module [hp-wmi-fan-and-backlight-control](https://github.com/TUXOV/hp-wmi-fan-and-backlight-control)
since 0.0.4. Both only on the boards in their own list:

| Board | Laptop | Linux 7.3 | Linux 7.4 | next Linux | module 0.0.4 | module, newest | |
|---|---|---|---|---|---|---|---|
| 88D2 |  |  |  | yes |  |  |  |
| 8902 |  | yes | yes | yes | yes | yes |  |
| 8A3D | Victus 15-fb0xxx | yes | yes | yes | yes | yes | **only read, see below** |
| 8A44 | OMEN 16-n0xxx | yes | yes | yes | yes | yes |  |
| 8A4D | OMEN 16-k0xxx | yes | yes | yes | yes | yes |  |
| 8B2F |  | yes | yes | yes | yes | yes |  |
| 8BA9 |  | yes | yes | yes | yes | yes |  |
| 8BAA |  | yes | yes | yes | yes | yes |  |
| 8BAB | OMEN 16-wf0xxx | yes | yes | yes | yes | yes |  |
| 8BB3 | OMEN Transcend 16 | yes | yes | yes | yes | yes |  |
| 8BBD | Victus 16-r0xxx (mine) |  |  |  |  |  | tested, with a module patched for it; see below |
| 8BBE | Victus 16-r0xxx | yes | yes | yes | yes | yes |  |
| 8BC2 | Victus 16-r0xxx | yes | yes | yes | yes | yes |  |
| 8BCA | OMEN 16-xf0xxx | yes | yes | yes | yes | yes |  |
| 8BCD | OMEN 16-xd0xxx | yes | yes | yes | yes | yes |  |
| 8BD4 | Victus 16-s0xxx | yes | yes | yes | yes | yes |  |
| 8BD5 |  | yes | yes | yes | yes | yes |  |
| 8C2F | Victus 15-fb2xxx |  |  |  |  | yes | **only read, see below** |
| 8C30 | Victus 15-fb1xxx |  |  | yes |  |  |  |
| 8C76 | OMEN 16-wf1xxx | yes | yes | yes | yes | yes |  |
| 8C77 | OMEN 16-wf1xxx | yes | yes | yes | yes | yes |  |
| 8C78 | OMEN 16-wf1xxx | yes | yes | yes | yes | yes |  |
| 8C99 | Victus 16-r1xxx | yes | yes | yes | yes | yes |  |
| 8C9A | Victus 16-r1xxx |  |  | yes |  |  |  |
| 8C9C | Victus 16-r1xxx | yes | yes | yes | yes | yes |  |
| 8CC0 | OMEN 16-ae0xxx |  |  | yes |  |  |  |
| 8D24 | OMEN 16-ap0xxx |  |  | yes |  |  |  |
| 8D26 | OMEN 16-ap0xxx | yes | yes | yes | yes | yes |  |
| 8D2F | OMEN 16-am0xxx |  |  |  |  |  | **only read, see below** |
| 8D3F | OMEN 16-am0xxx |  | yes | yes |  |  |  |
| 8D40 |  |  | yes | yes |  |  |  |
| 8D41 |  | yes | yes | yes | yes | yes |  |
| 8D42 |  |  | yes | yes |  |  |  |
| 8D87 | OMEN MAX 16-ak0xxx | yes | yes | yes | yes | yes |  |
| 8D88 |  | yes | yes | yes | yes | yes |  |
| 8DD0 | Victus 15-fb3xxx |  | yes | yes |  | yes | **only read, see below** |
| 8DD6 | OMEN MAX 16-ak0xxx | yes | yes | yes | yes | yes |  |
| 8DE1 | HP Laptop 15-fd1xxx |  | yes | yes |  |  |  |
| 8E35 | OMEN 16-ap0xxx | yes | yes | yes | yes | yes |  |
| 8E41 | OMEN Transcend 14 |  | yes | yes |  |  |  |
| 8F06 | OMEN 16-ap1xxx |  |  | yes |  |  |  |
| 8F1C | OMEN 16-am2xxx |  | yes | yes |  |  |  |
| 8F21 | OMEN 16-ap1xxx |  |  | yes |  |  |  |

(Names as in the kernel's commits and the module's issues; without one, neither says it. HP uses one name for several boards.)

**"Automatic" stops the fans on some boards.** There the driver's own automatic mode leaves both fans at 0 RPM for up to two
minutes, also under load:

- 8A3D: fixed in the code for the next Linux ([commit fcd004a14a](https://github.com/torvalds/linux/commit/fcd004a14aeb9d548b599a53fa1be63733fc7827)), not in 7.3 and 7.4.
- 8C2F, 8DD0: fixed in the module's newest code (after 0.0.4). The kernel's fix for 8DD0 is [still waiting](https://patchwork.kernel.org/project/platform-driver-x86/patch/20261223211233.14444-1-siddharthashashwat@gmail.com/).
- 8D2F: [reported with a patch](https://patchwork.kernel.org/project/platform-driver-x86/patch/20261210051943.20472-3/), 0 RPM up to 102 °C; no kernel has it yet.

Solwind gives the fans back with that mode, so on these four boards the plugin only reads.

**My 8BBD does it too, so expect it on every board in the table.** Measured on 27 December 2026: after `solwind quit` both
fans stood still for 122 to 125 seconds each time, and with a growing load the CPU reached 93 °C without them starting. No setting
of the driver avoids it. That is why Solwind's fan helper watches the fans for three minutes after it gave them back:
standing still at 75 °C for 5 seconds, they run at 100 % until it is below 60 °C. After quitting Solwind under load the fans
can therefore stop and then get loud once or twice; then the firmware has them.

- The lowest speed Solwind writes is 42 % of the board's top speed; the driver itself raises what is below its own table.
- Not the module's 0.0.1 (August 2025): it shows the files on every board, and by its source, only reading `pwm1` divides by zero in the kernel on one without a fan table. 0.0.2 and 0.0.3 have no `pwm1`, so the plugin doesn't fit.
- 8E5F takes speeds and ignores them ([issue 9](https://github.com/TUXOV/hp-wmi-fan-and-backlight-control/issues/9)); neither list has it.
- Older OMEN and Victus boards not in the table have no speeds in either driver: NBFC, if it has a config.

## HP keyboard lights

The official kernel has none yet. Three modules do:

| Plugin | Needs | Which keyboards |
|---|---|---|
| `HP/hp-wmi-keyboard` | hp-wmi-fan-and-backlight-control: `hp::kbd_backlight` | one zone, RGB (the module asks the firmware, no list of boards) |
| `HP/hp-wmi-keyboard-zones` | the same, 0.0.3 or newer: `hp::kbd_zoned_backlight-*` or `hp::kbd_backlight_zone*` | four zones: one color, or one per zone where your Solwind offers it |
| `HP/hp-wmi-rgb-zones` | the module [victus-control](https://github.com/Batuhan4/victus-control) installs, or [hp-omen-linux-module](https://github.com/pelrun/hp-omen-linux-module): `hp-wmi/rgb_zones` | four zones, color only |

The four zones are `hp::kbd_zoned_backlight-{right,center,left,wasd}` in module 0.0.4 ([names](https://github.com/TUXOV/hp-wmi-fan-and-backlight-control/blob/0.0.4/hp-wmi.c#L652-L657), [lights](https://github.com/TUXOV/hp-wmi-fan-and-backlight-control/blob/0.0.4/hp-wmi.c#L2129-L2130))
and `rgb_zones/zone00`–`03` in victus-control's ([folder](https://github.com/Batuhan4/hp-wmi-fan-and-backlight-control/blob/95a721a168416490af8f6e9a587e5e09c651900b/hp-wmi.c#L1590-L1592), [files](https://github.com/Batuhan4/hp-wmi-fan-and-backlight-control/blob/95a721a168416490af8f6e9a587e5e09c651900b/hp-wmi.c#L1752-L1753)). A color per zone works with either where your Solwind offers it. From the source, not tried on hardware.

White keyboards and per-key RGB have no driver. Known: after sleep or a locked screen the module can say brightness 0 while
the light is on ([issue 3](https://github.com/TUXOV/hp-wmi-fan-and-backlight-control/issues/3)); Solwind writes the brightness back after waking up.

## Monster

A Monster series name doesn't say which body is inside. The body column below is inferred from the PCI subsystem vendor in each
report: `1558` is Clevo, `1d05` is AIstone, read here as Tongfang/Uniwill. "Loads" means tuxedo-drivers accepts the processor.

| Model | Processor | Body | tuxedo-drivers loads | Source |
|---|---|---|---|---|
| Abra A5 V16.7 | i5-11400H | Clevo NH58HHQ | yes | [report](https://linux-hardware.org/?probe=4bfc62fa70), [issue 2](https://github.com/Solwind-app/Solwind/issues/2) |
| Abra A5 V21.5 | i5-12450H | Clevo | yes | [report](https://linux-hardware.org/?probe=7c3236e32f) |
| Abra A5 V20.2 | i5-13500H | Uniwill | no | [report](https://linux-hardware.org/?probe=7c8b0185ad) |
| Tulpar T5 V23.2 | i7-12650H | Clevo | yes | [report](https://linux-hardware.org/?probe=9a4e30b1f6) |
| Tulpar T7 V20.8 | i7-12700H | Uniwill | yes | [report](https://linux-hardware.org/?probe=e7cc7b7cff) |
| Tulpar T7 V26.1 | i7-13700H | Clevo | no | [report](https://linux-hardware.org/?probe=d60fb33b4d) |
| Huma H4 V6.1 | Ultra 7 155H | Uniwill | no | [report](https://linux-hardware.org/?probe=7aac66c850) |
| Tulpar T6 V2.1 | Ultra 7 155H | Clevo NL5xLU | no | [notes](https://github.com/HawkOsm/clevo-linux-fixes/blob/d13091777db672fc2336375a33706c9f3c9086db/docs/reference/tulpar-t6-v21-hardware.md) |
| Tulpar T7 V25.1 | | MSI-based, SteelSeries `1038:113a`; the light stays off on Linux | | [report](https://github.com/linuxhw/hw-probe/issues/209) |

What to expect (nothing tried except the V16.7 keyboard, where the owner had color and brightness working with a plugin of their own):

- **Clevo and the driver loads**: [`Clevo/clevo-keyboard`](Clevo/clevo-keyboard) or [`-zones`](Clevo/clevo-keyboard-zones), and [`Clevo/tuxedo-io-fan`](#clevo-fans).
- **Uniwill and the driver loads**: the keyboard is still [`Clevo/clevo-keyboard`](Clevo/clevo-keyboard) (`tuxedo_keyboard` registers the same
  name); no fan control. Not the `Uniwill/*` plugins: Monster isn't in [`uniwill-acpi`'s list](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/uniwill/uniwill-acpi.c#L3075).
- **Newer processor**: TUXEDO's driver deliberately doesn't load ("[Going forward we only run the drivers on in house tested
  devices](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_compatibility_check/tuxedo_compatibility_check.c#L202)").
  There is nothing Solwind can use there today.

To see your own body, look for `0x1558` (Clevo) or `0x1d05` (Uniwill) in this list (it only reads; from Solwind 1.6.0 `solwind report` says it too):

```sh
cat /sys/bus/pci/devices/*/subsystem_vendor | sort | uniq -c
```

Then [send a hardware report](https://github.com/Solwind-app/Solwind/issues/new?template=hardware-report.yml): that is how this table fills.

## Clevo fans

`Clevo/tuxedo-io-fan` (Solwind 1.6.0) drives the fans through [`/dev/tuxedo_io`](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_io/tuxedo_io.c#L808-L848) of tuxedo-drivers, which [loads only on some laptops](#clevo-uniwill-and-tuxedo-keyboard-lights). **Not tried on a real laptop**: it only reads until you run `solwind helper test`. How Solwind handles it: [HELPER.md](https://github.com/Solwind-app/Solwind/blob/main/docs/HELPER.md#a-clevos-fans).

- It reads each fan's speed in percent and its temperature. There is no RPM, so Solwind can't see a fan that stands still, and `solwind plugin measure` doesn't work.
- `minPercent` is 100: for now it is automatic or full speed.
- Below 25 % is never written: the driver [turns less than 12.5 % into 0 and up to 25 % into 25 %](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_io/tuxedo_io.c#L363-L375).
- That `fan1` is the CPU's and `fan2` the GPU's **isn't verified**. In the [Monster report](https://github.com/Solwind-app/Solwind/issues/2) the first channel read 91 °C and the second 59 °C during a build: it fits, but it isn't proof.
- If you load the driver after `solwind-helper` started, restart it: `sudo systemctl restart solwind-helper`.
- Don't run TUXEDO Control Center next to it: it writes the same fans, and Solwind doesn't notice.

## Clevo, Uniwill and TUXEDO keyboard lights

The plugins are written from the drivers' source; none was tried on hardware, except what the Clevo row says.

| Plugin | Needs | Which keyboards |
|---|---|---|
| `Clevo/clevo-keyboard` | [tuxedo-drivers](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/clevo_leds.h#L301), Solwind 1.6.0 | one zone RGB: Clevo, and [Uniwill](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/uniwill_leds.h#L225-L232) |
| `Clevo/clevo-keyboard-zones` | the same | [three zone Clevo](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/clevo_leds.h#L428-L447): a color per zone |
| `Uniwill/uniwill-rgb-keyboard` | the kernel's [`uniwill-acpi`](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/uniwill/uniwill-acpi.c), Linux 7.3 or newer | one zone, RGB |
| `Uniwill/uniwill-white-keyboard` | the same | white |
| `TUXEDO/tuxedo-nb04-keyboard` | [tuxedo-drivers](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_nb04/tuxedo_nb04_kbd_backlight.c#L143), Linux 7.2 or newer | one zone, RGB |
| `TUXEDO/tuxedo-white-keyboard` | tuxedo-drivers: `white:kbd_backlight` of [Clevo](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/clevo_leds.h#L204), [Uniwill](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/uniwill_leds.h#L193) and [NB05](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_nb05/tuxedo_nb05_kbd_backlight.c#L76) bodies | white |

- `uniwill-acpi` takes the models in [its DMI list](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/uniwill/uniwill-acpi.c#L3075), mostly TUXEDO. The light is `uniwill:multicolor:kbd_backlight` in [7.3](https://github.com/torvalds/linux/blob/v7.3/drivers/platform/x86/uniwill/uniwill-acpi.c#L1763) and `uniwill:rgb:kbd_backlight` in [7.4](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/uniwill/uniwill-acpi.c#L1822); the plugin takes both. Each color channel goes to [50](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/uniwill/uniwill-acpi.c#L355). The driver puts the light back [after sleep](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/uniwill/uniwill-acpi.c#L2617).
- tuxedo-drivers loads on [TUXEDO's own DMI names, or on the CPUs in its list](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_compatibility_check/tuxedo_compatibility_check.c#L36-L195): Intel up to [Alder Lake](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_compatibility_check/tuxedo_compatibility_check.c#L148-L149) (Tiger Lake [included](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_compatibility_check/tuxedo_compatibility_check.c#L145-L146); no Raptor Lake or newer) and AMD up to the [Ryzen 5000 models](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_compatibility_check/tuxedo_compatibility_check.c#L193). On other laptops it [doesn't load](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_keyboard.c#L202), and neither the light nor anything else of it shows up.
- A Uniwill body before Linux 7.2: the driver [tells the colors' top value only from 7.2](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/uniwill_leds.h#L203-L205) and its brightness top is [4](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/uniwill_leds.h#L56), so Solwind would write colors up to 4, which the driver [turns into 0](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/uniwill_leds.h#L109-L111). Use Linux 7.2 or newer there.
- The driver [sets the color to its default at load](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/clevo_leds.h#L409) and puts the light back [after sleep](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/clevo_keyboard.h#L1047-L1052); Solwind writes your color again at start, when the light is on.
- NB04 before Linux 7.2: the driver [sends the color as it is](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_nb04/tuxedo_nb04_kbd_backlight.c#L52) and [tells the top value only from 7.2](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_nb04/tuxedo_nb04_kbd_backlight.c#L69), so colors come out very dim.
- Three zone Clevo registers [three lights of one name](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/clevo_leds.h#L301) (the kernel [adds `_1`, `_2`](https://github.com/torvalds/linux/blob/v7.4/drivers/leds/led-class.c#L455-L467)); Solwind 1.5.0 would color only one, so both Clevo plugins need 1.6.0.
- **No plugin** for the [four-zone](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/ite_8291/ite_8291.c#L661) and [per-key](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/ite_8291/ite_8291.c#L508) keyboards of the ITE drivers: they use the same name for every light.

## ASUS TUF keyboard color

`ASUS/asus-tuf-keyboard` (Solwind 1.6.0) writes the kernel's [`kbd_rgb_mode`](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/asus-wmi.c#L1065-L1117) of `asus::kbd_backlight`: a static color, applied and never saved to the BIOS. The color can't be read back, so it is written at every start. From the source, not tried on hardware.

On some newer TUF models the write is accepted and the light doesn't change: it is another device ([asusctl#284](https://github.com/OpenGamingCollective/asusctl/issues/284), [#470](https://github.com/OpenGamingCollective/asusctl/issues/470)).

## Casper Excalibur

`Casper/excalibur-keyboard` (Solwind 1.6.0) needs the [excalibur-wmi](https://github.com/thekayrasari/excalibur/blob/12dc0240502065ee26aef4b7048b58362a1dd699/excalibur.c#L218-L221) module, which isn't in the kernel: left, middle, right and the corner lights, a color each. From the source, not tried on hardware. By its source the driver doesn't write the light at load ([brightness reads 0](https://github.com/thekayrasari/excalibur/blob/12dc0240502065ee26aef4b7048b58362a1dd699/excalibur.c#L1078)) and has [no handler for sleep](https://github.com/thekayrasari/excalibur/blob/12dc0240502065ee26aef4b7048b58362a1dd699/excalibur.c#L1141-L1146).

If you allowed keyboard writing before Solwind 1.6.0, run `solwind kbd allow` once more: the rule now takes these light names too.

## ASUS fans

`ASUS/asus-fan-curve` needs the kernel's `asus_custom_fan_curve` (asus-wmi). There is no list of boards: the driver asks the
firmware for a factory curve of each fan, and the laptop has the files if it gets one. Only the E410MA is left out.

- People report curves on GA401, GA403UV, GU605, G614JVR, G834JY, GX650PY, FX507ZM and other TUF models, and the RC73XA handheld. None on the Vivobook S14 M5406 and UX8402ZE.
- `minPercent` is 100, so for now it is automatic or full speed. No lowest safe speed is known that holds for all of them: one handheld never goes below about 50 %, others allow 0 %. If you own one, measure yours and tell me.
- **Not together with asusd** (asusctl): it writes the same curves whenever the profile or the power source changes.
- The driver drops all curves when the power profile changes and doesn't bring them back after sleep. Solwind writes them again after sleep, and when the driver says that they are off. Reports of curves ignored or lost: [162](https://github.com/OpenGamingCollective/asusctl/issues/162), [442](https://gitlab.com/asus-linux/asusctl/-/work_items/442), [506](https://gitlab.com/asus-linux/asusctl/-/work_items/506).

## Lenovo fans

`Lenovo/lenovo-wmi-fan` needs `lenovo_wmi_other`, in the official kernel since Linux 7.0. No list of boards either: the
firmware says which fans take a speed, and their lowest and highest.

- Works in a report: 83KY. Takes the speeds and does nothing: LOQ 82XW ([report](https://patchwork.kernel.org/patch/15080338/)).
- The kernel's documentation says settings of this interface count only in the *custom* power profile. Whether the fans need it, nobody has said. If a speed does nothing, try that profile.
- It never goes below 40 % of the fan's top speed: the driver takes speeds so low that the fan stops.
- [LenovoLegionLinux](https://github.com/johnfanv2/LenovoLegionLinux) is another driver, and no plugin here uses it on purpose: on many models its curves are levels 1 to 10, and a wrong value has [turned laptops off](https://github.com/johnfanv2/LenovoLegionLinux/blob/main/docs/known-issues.md).

## Acer fans

`Acer/acer-wmi-fan` needs the kernel's `acer-wmi` with `pwm1` and `pwm1_enable`. The driver has them only on the models in
its own list, by the product name (`cat /sys/class/dmi/id/product_name`):

| Model | Since |
|---|---|
| Nitro AN515-58 | [Linux 6.19](https://github.com/torvalds/linux/blob/v6.19/drivers/platform/x86/acer-wmi.c) |
| Predator PH16-72 | Linux 6.19 |
| Predator PHN16-72 | Linux 6.19 |
| Predator PT14-51 | Linux 6.19 |
| Nitro AN16-41 | [Linux 7.4](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/acer-wmi.c#L684-L692) |
| Nitro ANV15-51 | Linux 7.4 |

The list is [here](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/acer-wmi.c#L684-L773), what each model gets [here](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/acer-wmi.c#L465-L501). **Nobody has run the plugin on any of them.**

- The hwmon is [`acer`](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/acer-wmi.c#L3168-L3171). `pwm1` and `fan1_input` are the CPU fan, `pwm2` and `fan2_input` [the GPU fan](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/acer-wmi.c#L2970-L2978). A fan the firmware doesn't report [has no files](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/acer-wmi.c#L2980-L3011).
- A speed is [0 to 255](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/acer-wmi.c#L3092-L3097), which the driver turns into the firmware's percent. Each fan has [its own mode](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/acer-wmi.c#L3098-L3115): 0 turbo (full speed, a mode of its own), 1 manual, 2 automatic.
- `minPercent` is 100, so for now it is automatic or full speed: no source says which lower speed is safe. If you own one, measure yours and tell me.
- The driver has no watchdog, and doesn't touch the fan mode [at sleep, shutdown or unload](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/acer-wmi.c#L2862-L2932). What the firmware does when it gets the fans back on automatic isn't in the code.
- **The turbo key of the three Predators** [writes the fan mode itself](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/acer-wmi.c#L2107-L2147) ([when](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/acer-wmi.c#L2575-L2584)): turbo, and automatic when pressed again. By Solwind's code (not tried): while it drives a fan it writes its speed again within seconds, so that fan stays on Solwind's setting; the rest of turbo (light, overclock) stays. With the fans on automatic, turbo takes them and Solwind shows them as automatic. Once Solwind may write, quitting it, sleeping or choosing Auto there puts them back on automatic, also out of turbo.
- AN515-58: one report ([a patch not yet accepted](https://patchwork.kernel.org/project/platform-driver-x86/patch/CACy5qBZiR8DptHM+c2M+0nB8o+wRXZwNEJ2nKPv5SQ+4haRB8A@mail.gmail.com/)) says that after hibernation, fan mode writes succeed and do nothing until `fan1_input` is read once. If full speed has no effect after waking up, that may be it.
- Other Acer laptops: the driver has no speeds for them. NBFC, if it has a config.

## Alienware and Dell G fans

`Alienware/alienware-fan-boost` needs `alienware_wmi` with `fan1_boost`, in the official kernel since Linux 6.16. It has a list
of models:

Alienware 16 Area-51, 16X Aurora, 18 Area-51, 16 Aurora, Area-51m, m15, m16 R1, m16 R1 AMD, m16 R2, m17, m18, x15, x16, x17, Area-51 AAT2250 (since 7.4), and the Dell G3, G5, G15 and G16 series. (Any model whose name begins like that.)

- A boost is **added** to the firmware's own speed: 60 % means 60 % of what is left up to the top, not 60 % speed. The fans never run slower than the firmware wants.
- On some models it only works in the *custom* power profile (the kernel's documentation). If the fans don't get louder, try that.
- Every fan the driver has gets the boost, up to six.

## MSI

`MSI/msi-fan` and `MSI/msi-ec-keyboard` need the module [msi-ec](https://github.com/MControlSuite/msi-ec), built by yourself or from DKMS. The msi-ec in
the official kernel only knows the battery limits, and its `msi_wmi_platform` only reads fan speeds.

- `MSI/msi-fan` uses `cooler_boost`: only max fan works. There are no speeds in between, and Solwind's safety limit doesn't act on fans that are on automatic. Fan curves for MSI are [a patch](https://patchwork.kernel.org/project/platform-driver-x86/cover/20250511204427.327558-1-lkml@antheas.dev/) that no official kernel has, and on laptops it doesn't bring the factory curve back.
- `MSI/msi-ec-keyboard` is the brightness of single-color keyboards, 0 to 3. On some RGB models the light is there and does nothing ([677](https://github.com/MControlSuite/msi-ec/issues/677)).
- `MSI/msi-steelseries-keyboard` is the RGB light of the kernel's `hid-steelseries` (7.3 or newer), only on the [Raider A18 HX A9WJG and A7VHG](https://github.com/torvalds/linux/blob/v7.4/drivers/hid/hid-steelseries.c#L351-L367). From the source, not tried on hardware. By its source the driver [registers the light](https://github.com/torvalds/linux/blob/v7.4/drivers/hid/hid-steelseries.c#L532-L560) without writing it and has [no resume handler](https://github.com/torvalds/linux/blob/v7.4/drivers/hid/hid-steelseries.c#L680-L687): after start it reads brightness 0 until something sets it, and after sleep nothing in the driver puts the color back. On these two it goes before [OpenRGB](#openrgb), which is asked only without a kernel light.

The msi-ec module goes by the firmware's name (182 of them). All have `cooler_boost`; 106 have the keyboard light:

<details><summary>Both plugins</summary>

Bravo 15 A4DDR; Bravo 15 B5DD; Bravo 15 B5ED; Bravo 15 B7E; Bravo 15 B7ED; Bravo 15 C7UCX / C7V; Bravo 15 C7VFKP; Bravo 17 A4DDR / A4DDK; Bravo 17 C7VE; Creator 15 A10SD / A10SET / A10SFS; Creator 17 B11UE; Creator M14 A13VF; Creator M16 B13VF / Katana 15 B13VGK / Pulse 15 B13VGK; Crosshair 15 B12UEZ / B12UGSZ / Katana GF66 12UG / Pulse GL66 12UEK / 12UGK; Crosshair 17 A11UEK / Katana GF76 11UE / 11UG; Crosshair 17 B12UGZ / Katana GF76 12UG / Pulse GL76 12U; Cyborg 14 A13VF; Cyborg 15 A12VF / A13VF(K); GF63 8RC-249; GF63 Thin 10SCX(R) / 10SCS(R); GF63 Thin 10U(C/D) / 10SC; GF63 Thin 11UC / 11SC; GF63 Thin 9SC; GF63 Thin 9SCSR; GF65 Thin 10SCSXR / 10SD(R) / 10SE(R); GF65 Thin 10UE; GF65 Thin 9SE(X(R)) / 9SD; GF75 Thin 10SCSR; GF75 Thin 10SER; GF75 Thin 10UC / 10UD / 10SC; GF75 Thin 10UEK; GF75 Thin 9S(D/E); GF75 Thin 9SC; GF75 Thin 9SCSR; GL65 Leopard 9SD; GL75 Leopard 10SCXR; GL75 Leopard 10SDR / 10SFR / 10SEK; GP65 / GL65 Leopard 10S; GV62 8RD; Katana 15 B12VEK / B12VFK / B12VGK; Katana 17 B11UCX / Katana GF76 11UC / 11UD; Katana A17 AI B8VF; Katana GF66 11UE / 11UG; Katana GF66 12U(C/D) (ENE); Katana GF66 12UDO (ITE); Katana GF76 12UC; Modern 14 B10MW; Modern 14 B11M; Modern 14 B11MOU; Modern 14 B4MW; Modern 14 B5M; Modern 14 C12M; Modern 14 C5M; Modern 14 C7M; Modern 14 H D13M; Modern 15 A10M; Modern 15 A11M; Modern 15 A5M; Modern 15 B12HW; Modern 15 B12MO / B13M; Modern 15 B7M; Modern 15 H AI C1MG; Modern 15 H B13M; PS63 MODERN 8RD; Prestige 13 AI Evo A1MG; Prestige 13 AI+ Evo A2VMG; Prestige 14 A10SC; Prestige 14 A11SCX / A11SCS; Prestige 14 AI Evo C1MG; Prestige 14 AI Evo C2HMG; Prestige 14 AI Studio C1UDXG; Prestige 14 Evo A12M; Prestige 14 Evo B13M / Summit E14 Flip Evo A13MT; Prestige 14 Flip AI+ D3MTG; Prestige 15 A10SC; Prestige 15 A11SCX; Prestige 15 A12SC / A12UC; Prestige 16 AI Evo B1MG; Prestige 16 AI+ Evo B2VMG; Prestige 16 AI+ MercedesAMG B2VMG; Prestige 16 Studio A13VE; Prestige A16 AI+ A3HMG / Summit A16 AI+ A3HMTG; Pulse GL66 11UDK / Katana GF66 11UC / 11UD; Stealth 15 A13V; Stealth 15M B12UE; Summit 13 AI+ Evo A2VM; Summit E13 Flip A12MT; Summit E13 Flip Evo A13MT; Summit E14 Evo A12M / E14 Flip Evo A12MT; Summit E16 AI Studio A1VETG; Summit E16 Flip A11UCT; Summit E16 Flip A12UCT / A12MT; Thin 15 B12UCX / B12VE; Thin A15 B7VF; Thin GF63 12HW; Thin GF63 12UC(X) / 12V(E/F); Venture 14 AI A2HMG; Venture A14 AI+ A3HMG; Venture A15 AI A2HMG / A2HMTG

</details>
<details><summary>Only the fans (76 firmwares)</summary>

Alpha 15 B5EE / B5EEK; Alpha 17 B5EEK; Alpha 17 C7VF / C7VG; Creator 15 A11UE; Creator Z16 A11UE; Creator Z16 A12U; Creator Z17 A12UGST; CreatorPro Z16HXStudio B13VJTO / B13VKTO; Crosshair 16 HX AI D2XW(GKG); Cyborg 15 AI A1VFK; Cyborg 15 B13WFKG / B2RWFKG / B2RWEKG; Delta 15 A5EFK; GE63 Raider 8RE; GE66 Raider 10SF; GE66 Raider 11UE / GP66 Leopard 11UG / 11UH; GE75 Raider 10 SF / SFS / SGS; GE76 Raider 10UG; GE76 Raider 11U / 11UE / 11UH / GP76 Leopard 11UG; GP66 Leopard 10UG / 10UE / 10UH; GP72 7REX Leopard Pro; GS65 Stealth 8S / 9S(D/F); GS65 Stealth Thin 8RE / 8RF; GS66 Stealth 10SE / 10SFS / 10SGS; GS66 Stealth 10UE; GS66 Stealth 11UE / 11UG; GS75 Stealth 10SF; GS75 Stealth 8SF / 9SF; GT72 6QE Dominator Pro; GT76 Titan DT 9 SF / SFS / SG / SGS; Katana 15 HX B14WEK / B14WGK; Katana 17 B12UCXK / B12VEK; Katana 17 HX B14WGK; Katana A15 AI B8V; P65 Creator 8RE; P75 CREATOR 9SG; Pulse 16 AI C1VGKG/C1VFKG; Pulse/Katana 17 B13V/GK; Raider 18 HX AI A2XWJG / Titan 18 HX Dragon Edition; Raider A18 HX A7VIG; Raider GE67 HX 12U; Raider GE68 HX 14VGG; Raider GE68 HX 14VIG / Vector 16 HX A13V* / A14V*; Raider GE68HX 13V(F/G) / Vector GP68HX 13VF; Raider GE76 12UE / 12UGS / Vector GP76 12UH; Raider GE77 HX 12UGS; Raider GE78 HX 14VHG / Vector 17 HX A13VHG / A14V; Raider GE78 HX Smart Touchpad 13V; Raider GE78HX 13VI; Stealth 14 AI Studio A1VGG / A1VFG; Stealth 14 Studio A13VF; Stealth 15M A11SEK; Stealth 15M A11UEK; Stealth 16 AI A2HWFG; Stealth 16 AI Studio A1VFG; Stealth 16 AI Studio A1VHG; Stealth 16 Studio A13VG; Stealth 17 Studio A13VI; Stealth A16 AI+ A3XVFG / A3XVGG; Stealth A16 AI+ A3XWHG; Stealth A16 Mercedes AMG AI+ A3XWGG; Stealth GS66 12UE / 12UGS; Stealth GS76 11UG; Stealth GS77 12U(E/GS); Sword 16 HX B13V / B14V; Sword 17 HX B14VGKG; Titan 18 HX A14V; Titan 18 HX A2WJ; Titan GT77 12UHS; Titan GT77HX 13VH; Vector 16 HX AI A2XWHG / A2XWIG; Vector 17 HX AI A2XWHG; Vector A18 HX A9WHG; Vector GP66 12UGS; Vector GP68 HX 12V / 13V; WS75 10TK

</details>

## NBFC

`NBFC/nbfc` needs [NBFC-Linux](https://github.com/nbfc-linux/nbfc-linux) and a config for your model. Solwind only selects one and
tells NBFC the speeds; what is written to the embedded controller is the config's. **A config of another model can do damage.**
NBFC itself calls its search by similar names dangerous; check a config in read-only mode first ([how](https://github.com/Solwind-app/Solwind#fans-through-nbfc)).

- After `nbfc stop`, 46 of the configs leave the fan as it was written last. `solwind quit` puts it on automatic before.
- Laptops with Secure Boot need NBFC's `acpi_ec` module.

NBFC 1.3.0 comes with 327 configs:

<details><summary>HP (105)</summary>

HP 15 Notebook PC; HP 15-BW00x; HP 245 G7 Notebook PC; HP 250 G8 Notebook PC; HP 255 G8 Notebook PC; HP 620; HP Compaq 15-s103tx; HP Compaq 615; HP Compaq 625; HP Compaq 6530b; HP Compaq 6735s Turion X2 RM-72; HP Compaq 8710p; HP Compaq nw9440; HP Compaq Presario CQ40 Turion X2 RM-74; HP EliteBook 2560p; HP EliteBook 2570p; HP EliteBook 2760p; HP EliteBook 745 G5; HP EliteBook 830 G6; HP EliteBook 840 G2; HP EliteBook 8470p; HP EliteBook 850 G3; HP EliteBook 850 G5; HP EliteBook 8560p; HP EliteBook 8560w; HP EliteBook 8760w; HP EliteBook Folio 1040 G1; HP EliteBook Folio 9470m; HP EliteBook Folio 9470m_i5-3427u_bios-F.66; HP ENVY dv6-7xxx; HP ENVY dv7-7xxx; HP ENVY m6 1206dx; HP ENVY m6 Sleekbook; HP ENVY m6-1254eo; HP ENVY x360 15-w104ne; HP ENVY x360 2-in-1 Laptop 15-fh0xxx; HP ENVY x360 Convertible 13-ag0xxx; HP ENVY x360 Convertible 15-bq1xx; HP ENVY x360 Convertible 15-cn0xxx; HP Laptop 14-cm0xxx; HP Laptop 14-dk0xxx; HP Laptop 15s-eq2xxx; HP Laptop 15s-eq3xxx; HP Laptop 15s-fq5xxx; HP Laptop 15s-gr0xxx; HP Laptop 17-bs0xx; HP Laptop 17-by1xxx; HP Laptop 17-ca1xxx; HP Notebook 15-ac1xxx; HP Notebook 15-ba010ng; HP Omen 15-dc00xxxx; HP Omen 16 n0xxx; HP OMEN Laptop 15-en0xxx; HP OMEN Notebook PC 15; HP Pavilion 14-v066br; HP Pavilion 17 Notebook PC; HP Pavilion 17-ab240nd; HP Pavilion dk15; HP Pavilion dv6; HP Pavilion dv6 6190; HP Pavilion Gaming Laptop 15-dk0xxx; HP Pavilion Gaming Laptop 15-ec0xxx; HP Pavilion Gaming Laptop 15-ec1xxx; HP Pavilion Gaming Laptop 15-ec2xxx; HP Pavilion HDX18; HP Pavilion Laptop 15-cw0xxx; HP Pavilion x360 Convertible 14-dh1xxx; HP Pavilion x360 Convertible 15-br0xx; HP ProBook 430 G1; HP ProBook 440 G3; HP ProBook 450 G1; HP ProBook 450 G2; HP ProBook 4520s; HP ProBook 4530s; HP ProBook 4535s; HP ProBook 4540s; HP ProBook 4710s; HP ProBook 4720s; HP ProBook 5320m; HP ProBook 5330m; HP ProBook 640 G1; HP ProBook 6455b; HP ProBook 6460b; HP ProBook 6465b; HP ProBook 650 G1; HP ProBook 650 G2; HP ProBook 6550b; HP ProBook 6560b; HP Spectre x360 Convertible 13-ae0xx; HP Spectre x360 Convertible 14-ea0xxx; HP Spectre x360 Convertible 15-ch0xx; HP Spectre x360 Convertible 15-df1015ng; HP Spectre x360 Convertible 15t-df1xx; HP Victus 15-fb0xxx; HP Victus 15-fb3xxx; HP Victus 16-e0175AX; HP Victus 16-e0xxx; HP Victus 16-s0xxx; HP ZBook 15; HP ZBook 15 G3; HP ZBook 15 G4; HP ZBook 17 G2; HP ZBook Fury 15 G7; HP ZBook Studio G3; HP ZBook Studio x360 G5

</details>
<details><summary>Acer (78)</summary>

Acer Aspire 1410; Acer Aspire 1810T; Acer Aspire 1810TZ; Acer Aspire 1825PTZ; Acer Aspire 4750G; Acer Aspire 5738G; Acer Aspire 5745G; Acer Aspire 5749; Acer Aspire 5930; Acer Aspire 7551G; Acer Aspire 7735; Acer Aspire 7740G; Acer Aspire 7741G; Acer Aspire A315-57G-74A3; Acer Aspire A514-54; Acer Aspire A515-48M; Acer Aspire A715-41G; Acer Aspire E1-522; Acer Aspire E1-570G; Acer Aspire E1-572G; Acer Aspire E1-772; Acer Aspire E5-471G; Acer Aspire E5-475G; Acer Aspire E5-575G; Acer Aspire E5-731; Acer Aspire ES1-512; Acer Aspire ES1-711; Acer Aspire LT-10Q; Acer Aspire One AO531h; Acer Aspire One AO721; Acer Aspire One AO751h; Acer Aspire One AOA110; Acer Aspire One AOA150; Acer Aspire S3; Acer Aspire S7-191; Acer Aspire S7-391; Acer Aspire V13; Acer Aspire V3-371; Acer Aspire V3-571G; Acer Aspire V5-472PG; Acer Aspire V5-551; Acer Aspire V5-572G; Acer Aspire VN7-572G V15 Nitro; Acer Aspire VN7-572G V15 Nitro BE; Acer Aspire VN7-591G V15 Nitro BE; Acer Aspire VN7-593G V15 Nitro BE; Acer Aspire VN7-791G V17 Nitro BE; Acer Aspire VN7-792G V17 Nitro BE; Acer Aspire VN7-793G V17 Nitro BE; Acer Extensa 5220; Acer Extensa 5630Z; Acer LT-10Q; Acer NC-A315-55G-73N7; Acer Nitro AN515-42; Acer Nitro AN515-43; Acer Nitro AN515-44; Acer Nitro AN515-45; Acer Nitro AN515-47; Acer Nitro AN515-51; Acer Nitro AN515-54; Acer Nitro AN515-57; Acer Nitro AN515-58; Acer Nitro AN517-52; Acer Nitro AN517-54; Acer Nitro AN715-51; Acer Nitro ANV15-52; Acer Nitro V15-41; Acer Predator 17 G9-793-782K; Acer Predator G3-572; Acer Predator PH315-52; Acer Predator PH315-53; Acer Predator PH315-54; Acer Predator PH315-55; Acer Swift SF314-54G; Acer Swift SFE16-43; Acer Swift SFX14-41G; Acer TravelMate 7730G; Acer TravelMate P253

</details>
<details><summary>ASUS (55)</summary>

Asus F5SR; Asus G53SX; Asus K43SD; Asus K43U; Asus K46C; Asus K501LX; Asus K501UX; Asus M52VA; Asus N550JV; Asus N550JX; Asus N551JB; Asus N56JR; Asus N56VZ; Asus ROG G501JW; Asus ROG G751JL; Asus ROG G751JT; Asus ROG G751JY; Asus ROG G752VS; Asus ROG G752VT; Asus ROG G752VY; Asus ROG G75VX; Asus ROG GL702VM; Asus ROG GL702ZC; Asus TP301UJ; Asus Transformer 3 Pro; Asus Vivobook R540U; Asus Vivobook S15 K3502; ASUS Vivobook S15-5506MA; Asus Vivobook S400CA; Asus Vivobook TP301UA; ASUS VivoBook X505ZA_X505ZA; ASUS Vivobook X580VD; Asus X301A1; Asus X540LA; Asus X756UX; Asus Zenbook Flip UX360UAK; Asus Zenbook Pro UX550VD; Asus Zenbook Pro UX550VE; Asus Zenbook UX21E; Asus Zenbook UX301LA; Asus Zenbook UX302LA; Asus Zenbook UX310UA; Asus Zenbook UX310UAK; Asus Zenbook UX31A; Asus Zenbook UX32A; Asus Zenbook UX32LN; Asus Zenbook UX32VD; Asus Zenbook UX330UA; Asus Zenbook UX391U; Asus Zenbook UX410UQ; Asus Zenbook UX430UA; Asus Zenbook UX430UQ; Asus Zenbook UX51VZA; Asus Zenbook UX530U; ASUSTeK COMPUTER INC. X551CA

</details>
<details><summary>Lenovo (42)</summary>

Lenovo Ideacenter AIO 700-24AGR; Lenovo Ideapad 3 15IAU7; Lenovo Ideapad 500S-13ISK; Lenovo Ideapad 500S-14ISK; Lenovo Ideapad 510s; Lenovo Ideapad 710S; Lenovo Ideapad 710S Plus-13IKB; Lenovo Ideapad U160; Lenovo Ideapad U330p; Lenovo Ideapad U430p; Lenovo IdeaPad Y580; Lenovo ThinkPad 13; Lenovo ThinkPad Edge E520; Lenovo ThinkPad Helix; Lenovo Thinkpad L13; Lenovo ThinkPad L380 Yoga; Lenovo ThinkPad L390 i7-8565U; Lenovo Thinkpad L530; Lenovo Thinkpad L540; Lenovo ThinkPad T14 Gen2; Lenovo ThinkPad T430s; Lenovo ThinkPad T440s; Lenovo ThinkPad T490; Lenovo ThinkPad T540p; Lenovo ThinkPad T580; Lenovo ThinkPad X1 8th gen; Lenovo ThinkPad x121e; Lenovo ThinkPad x220i; Lenovo ThinkPad x230; Lenovo U31-70; Lenovo U41-70; Lenovo V330-IKB(81AX); Lenovo V580; Lenovo Yoga 11s; Lenovo Yoga 13 2191; Lenovo Yoga 2 13; Lenovo Yoga 3 14; Lenovo Yoga 500-15IBD; Lenovo Yoga 510; Lenovo Yoga 710; Lenovo Yoga 710 KabyLake; Lenovo Yoga Slim7

</details>
<details><summary>Packard Bell (9)</summary>

Packard Bell AOA110; Packard Bell AOA150; Packard Bell DOA150; Packard Bell DOTMA; Packard Bell DOTMU; Packard Bell DOTVR46; Packard Bell Easynote TJ65; Packard Bell EasyNote TK85; Packard Bell ENBFT

</details>
<details><summary>Sony (8)</summary>

Sony Corporation VGN-CR392_W; Sony Vaio SVE1711; Sony Vaio SVE1713Y1E; Sony Vaio SVF13N190X; Sony Vaio SVF14N1C5E; Sony VAIO SVF15N1C5E; Sony Vaio SVT1312M1ES; Sony Vaio VPCF12S1E

</details>
<details><summary>Others (30)</summary>

Alienware m15 R3; Colorful X15 AT 22; Dell Inspiron 7348; Dell Inspiron 7375; Dell Vostro 3350; Dell XPS M1530; Fujitsu ESPRIMO Mobile V5505; Gateway AOA110; Gateway AOA150; Gateway LT31; Gigabyte AERO 14KV8; Gigabyte Aero15x v8; Gigabyte Aero16; Gigabyte p35w v3; GPD G1617-01; GPD Pocket 4; GPD Win 2 (8100y); MECHREVO Jiaolong Series GK5NR0O; Medion Akoya P6612; Medion Akoya P6630; METAPHYUNI MetawillBook 02; MSI Bravo 17 C7VFKP; Razer Blade 14 2017; RedmiBook 14 (TM1814); Tongfang_X6RP57TW_AIstone; Toshiba Satellite L740; Toshiba Satellite L745; Vestel Smartboard Series-14XXXX; Wortmann AG TERRA MOBILE 1771; Xiaomi Mi Book (TM1613, TM1703)

</details>

## OpenRGB

`OpenRGB/openrgb` drives one keyboard of a running [OpenRGB](https://openrgb.org) server, one color on all keys. It is asked only when
the kernel has no keyboard light. Start the server yourself (`openrgb --server`): it looks for hardware everywhere, and
OpenRGB's README warns that hardware has been damaged before. Laptops OpenRGB 1.1 knows on Linux:

| Laptop | USB id |
|---|---|
| MSI with a SteelSeries keyboard; GE68HX; 3-zone | 1038:1122; 1038:113A; 1770:FF00 |
| Lenovo Legion, IdeaPad Gaming, four zones (2020 to 2023) | 048D:C955, C963, C965, C973, C975, C984, C985 |
| Lenovo Legion Y740, 7, 7S, 5 Gen 10, per key | 048D:C935, C956, C957, C967, C968, C977, C978, C987, C988, C997, C998, C195, C197 |
| Dell G series (AW-ELC) | 187C:0550, 0551 |
| Clevo and its resellers (Tuxedo, XMG ...) | 048D:600B, 8910 |
| ASUS ROG Strix SCAR 15, 17 | 0B05:19B6, 1866 |
| Acer Nitro | 0CF2:5130 |
| Gigabyte Aorus 17X, 15BKF | 0414:7A3F, 7A43 |
| Razer Blade | 1532:020F to 029D (35 models) |

Not there: HP OMEN (only on Windows) and Acer Predator. Your keyboard's id: `lsusb`. Known: newer MSI keyboards are missing ([5594](https://gitlab.com/CalcProgrammer1/OpenRGB/-/issues/5594), [6121](https://gitlab.com/CalcProgrammer1/OpenRGB/-/issues/6121)); whether a color survives sleep depends on the keyboard.

## Not done

- Uniwill fan speeds: `uniwill-acpi` only [reads the fans](https://github.com/torvalds/linux/blob/v7.4/drivers/platform/x86/uniwill/uniwill-acpi.c#L1329). tuxedo-drivers sets them through an ioctl, not through files, and [turns a fan off below a threshold](https://gitlab.com/tuxedocomputers/development/packages/tuxedo-drivers/-/blob/be20bb8a180ce265f0bf189e9f6e1046bdf908fb/src/tuxedo_io/tuxedo_io.c#L370-L375).
- MSI speeds between: msi-ec's modes are [auto, silent (fan off), basic and advanced](https://github.com/MControlSuite/msi-ec/blob/92102fc149707bc918cd9935eb80aca65c8310d6/README.md#L214-L222), with no file for the speed.
- Razer fans: only through [reverse-engineered HID commands](https://github.com/Razer-Linux/razer-laptop-control-no-dkms/blob/813c93788cd1c9316ec23304b248ac6feae2c150/razer_control_gui/src/daemon/device.rs#L819-L838), not through driver files.
- Casper fans: the driver [can't set a speed](https://github.com/thekayrasari/excalibur/blob/12dc0240502065ee26aef4b7048b58362a1dd699/README.md#L440).
- Lenovo, Dell and Gigabyte keyboard colors: no kernel light for them here; see [OpenRGB](#openrgb).

## Yours works, or doesn't?

In the file `solwind report` makes, under "What solwindd found (raw)", one light is one `led|` line. Three zones under one name (tuxedo-drivers' Clevo) look like this:

```
led|rgb:kbd_backlight|tuxedo_keyboard|/sys/class/leds/rgb:kbd_backlight      <- one zone keyboard: only this line
led|rgb:kbd_backlight_1|tuxedo_keyboard|/sys/class/leds/rgb:kbd_backlight_1  <- three zones: these two as well
led|rgb:kbd_backlight_2|tuxedo_keyboard|/sys/class/leds/rgb:kbd_backlight_2
```

Tell me with a [hardware report](https://github.com/Solwind-app/Solwind/issues/new?template=hardware-report.yml): the board, the
kernel or module version, and the fan speeds (RPM) at two settings. That is how a plugin gets from "untested" to tested, and a
wrong line here gets corrected.
