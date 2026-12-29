# Solwind plugins

The plugins of [Solwind](https://github.com/Solwind-app/Solwind): what drives a laptop's fans or keyboard light. Solwind itself comes without any; you install the ones your laptop needs, and only those are downloaded.

```sh
solwind plugins                          # the plugins, and which fit this laptop
solwind plugin install HP/hp-wmi-keyboard
solwind helper install HP/hp-wmi-fan     # a JSON fan plugin: Solwind's root fan helper runs it (asks for your password)
```

A plugin is one JSON file that says which files a driver has, or which fan service or light server to use. There is no code in it and nothing is built. The catalog lists every plugin with a pinned commit of this repository. It is published here, on the branch `catalog`, signed; Solwind asks for it, so a new plugin needs no new Solwind. `solwind plugin install` downloads only that plugin's file at exactly that commit (git checks the commit id) and puts it into `~/.local/share/solwind/plugins`. No sudo.

**Which boards and laptops each one works on, and what people report: [HARDWARE.md](HARDWARE.md).**

| Plugin | For | Tested |
|---|---|---|
| `HP/hp-wmi-fan` | HP Victus / OMEN fans through the hp-wmi driver's `pwm1` and `pwm2`: Linux 7.3 or newer, or the [hp-wmi-fan-and-backlight-control](https://github.com/TUXOV/hp-wmi-fan-and-backlight-control) module 0.0.4 or newer, on the boards in their lists. Only reads on 8A3D, 8C2F, 8D2F and 8DD0 ([why](HARDWARE.md#hp-fans)) | Victus 16-r0xxx (8BBD), with the module patched for that board, which neither list has yet |
| `ASUS/asus-fan-curve` | ASUS fans through the kernel's custom fan curves (`asus_custom_fan_curve`): automatic or full speed for now | no |
| `Lenovo/lenovo-wmi-fan` | Lenovo Legion fans through the kernel's `lenovo-wmi-other` driver (Linux 7.0 or newer) | no |
| `Alienware/alienware-fan-boost` | Alienware / Dell G fans: a boost on top of the firmware's own speed (`alienware-wmi`, Linux 6.16 or newer) | no |
| `Acer/acer-wmi-fan` | Acer Nitro and Predator fans through the kernel's `acer-wmi` (Linux 6.19 or newer), on [the models it lists](HARDWARE.md#acer-fans): automatic or full speed for now | no |
| `MSI/msi-fan` | MSI max fan (`cooler_boost`): full speed or automatic, no speeds in between and no safety limit of Solwind's. Needs the [msi-ec](https://github.com/MControlSuite/msi-ec) module, not the official kernel's | no |
| `Clevo/tuxedo-io-fan` | Fans of Clevo-made laptops (Monster, TUXEDO and others) through [tuxedo-drivers](HARDWARE.md#clevo-fans)' `tuxedo_io`: automatic or full speed for now (Solwind 1.6.0) | no |
| `NBFC/nbfc` | Fans through [NBFC-Linux](https://github.com/nbfc-linux/nbfc-linux) (needs NBFC with a config for your laptop) | HP Victus 16-r0xxx; Acer Aspire E5-573G (its E5-575G config) |
| `HP/hp-wmi-keyboard` | HP single-zone RGB keyboard light (`hp::kbd_backlight`, needs the [hp-wmi-fan-and-backlight-control](https://github.com/TUXOV/hp-wmi-fan-and-backlight-control) module), with effects | HP Victus 16-r0xxx (8BBD), module 0.0.4 |
| `HP/hp-wmi-keyboard-zones` | HP four-zone RGB keyboards (same module, 0.0.3 or newer) | no |
| `HP/hp-wmi-rgb-zones` | HP four-zone keyboards with the module of [victus-control](https://github.com/Batuhan4/victus-control) or [hp-omen-linux-module](https://github.com/pelrun/hp-omen-linux-module) (`rgb_zones`) | no |
| `MSI/msi-ec-keyboard` | MSI single-color keyboards, brightness only (needs the [msi-ec](https://github.com/MControlSuite/msi-ec) module, not the official kernel's) | no |
| `MSI/msi-steelseries-keyboard` | RGB keyboard of the MSI Raider A18 HX (`hid-steelseries`, Linux 7.3 or newer) | no |
| `Uniwill/uniwill-rgb-keyboard`, `Uniwill/uniwill-white-keyboard` | Keyboard light of Uniwill bodies (`uniwill-acpi`, Linux 7.3 or newer) | no |
| `TUXEDO/tuxedo-nb04-keyboard`, `TUXEDO/tuxedo-white-keyboard` | Keyboard light through [tuxedo-drivers](HARDWARE.md#clevo-uniwill-and-tuxedo-keyboard-lights) | no |
| `Clevo/clevo-keyboard` | One zone RGB keyboard of Clevo and Uniwill bodies through [tuxedo-drivers](HARDWARE.md#clevo-uniwill-and-tuxedo-keyboard-lights) (Solwind 1.6.0) | no; a Monster Abra A5 V16.7's owner had color and brightness working with a plugin of their own |
| `Clevo/clevo-keyboard-zones` | Three zone RGB keyboard of Clevo bodies through tuxedo-drivers, a color per zone (Solwind 1.6.0) | no |
| `ASUS/asus-tuf-keyboard` | ASUS TUF one zone RGB keyboard (`kbd_rgb_mode`), static color (Solwind 1.6.0) | no |
| `Casper/excalibur-keyboard` | Casper Excalibur keyboard zones and corner lights ([excalibur-wmi](https://github.com/thekayrasari/excalibur), Solwind 1.6.0) | no |
| `OpenRGB/openrgb` | RGB keyboards the kernel doesn't expose, through [OpenRGB](https://openrgb.org): one color and brightness. Start OpenRGB's server yourself; Solwind never does | no (tested against a fake server only) |

A fan plugin with "Tested: no" only reads the fans until you try it: `solwind helper install <name>`, then `solwind helper test <name>`.

## Writing one

`<Brand>/<name>/<name>.plugin.json`, one file. If the kernel driver offers the fans as hwmon files or the keyboard light in
`/sys/class/leds`, `solwind plugin probe` drafts it from your laptop and `solwind plugin check` reads it back. The guide (every
field, how to test it safely, how to send it) is
[docs/PLUGINS.md](https://github.com/Solwind-app/Solwind/blob/main/docs/PLUGINS.md) in the Solwind repository.

Plugins only read and write what a driver or a fan service offers; the safety rules stay in Solwind. Send yours as a
pull request: [CONTRIBUTING.md](CONTRIBUTING.md). A maintainer approves it before it gets into the catalog.

## Thanks

These plugins only use what others built: [NBFC-Linux](https://github.com/nbfc-linux/nbfc-linux), [hp-wmi-fan-and-backlight-control](https://github.com/TUXOV/hp-wmi-fan-and-backlight-control) by TUXOV and the kernel's `hp-wmi` developers, [msi-ec](https://github.com/MControlSuite/msi-ec) by BeardOverflow and its contributors, and [OpenRGB](https://openrgb.org). None of them is included here, and none of them made or supports these plugins.

## License

GPL-3.0 (see LICENSE), like Solwind.
