# Solwind plugins

The plugins of [Solwind](https://github.com/Solwind-app/Solwind): what drives a laptop's fans or keyboard light. Solwind itself comes without any; you install the ones your laptop needs, and only those are downloaded.

```sh
solwind plugins                          # the plugins, and which fit this laptop
solwind plugin install HP/hp-wmi-keyboard
solwind helper install HP/hp-wmi-fan     # a JSON fan plugin: Solwind's root fan helper runs it (asks for your password)
```

The catalog lists every plugin with a pinned commit of this repository. It is published here, on the branch `catalog`, signed; Solwind asks for it, so a new plugin needs no new Solwind. `solwind plugin install` downloads only that plugin's folder at exactly that commit (git checks the commit id), builds it on your machine against the installed Solwind and puts it into `~/.local/share/solwind/plugins`. No sudo.

| Plugin | For | Tested |
|---|---|---|
| `NBFC/nbfc` | Fans through [NBFC-Linux](https://github.com/nbfc-linux/nbfc-linux) (needs NBFC with a config for your laptop) | HP Victus 16-r0xxx |
| `HP/hp-wmi-fan` | HP Victus / Omen fans through the hp-wmi driver's `pwm1` and `pwm2`, on every board the driver has them for: the kernel's own (Linux 7.3 or newer) or the [hp-wmi-fan-and-backlight-control](https://github.com/TUXOV/hp-wmi-fan-and-backlight-control) module, each with its own list of boards | Victus 16-r0xxx (8BBD), with the module patched for that board, which neither list has yet |
| `ASUS/asus-fan-curve` | ASUS fans through the kernel's custom fan curves (`asus_custom_fan_curve`) | no |
| `Lenovo/lenovo-wmi-fan` | Lenovo Legion fans through the kernel's `lenovo-wmi-other` driver | no |
| `Alienware/alienware-fan-boost` | Alienware / Dell G fans: a boost on top of the firmware's own speed (`alienware-wmi`) | no |
| `MSI/msi-ec-keyboard` | MSI single-color keyboards, brightness only (`msiacpi::kbd_backlight`, needs the [msi-ec](https://github.com/BeardOverflow/msi-ec) module; not the official kernel's) | no |
| `OpenRGB/openrgb` | RGB keyboards the kernel doesn't expose, such as MSI's SteelSeries ones, through [OpenRGB](https://openrgb.org): one color and brightness. Needs OpenRGB installed; starts its server on 127.0.0.1 if it isn't running | no (tested against a fake server only) |
| `MSI/msi-fan` | MSI fans through the `msi-wmi-platform` fan curve patches (not in the official kernel) or the out-of-tree [msi-ec](https://github.com/BeardOverflow/msi-ec) module. Never writes the embedded controller. It only reads for now: the fan helper can't describe MSI's curves and `cooler_boost` yet | no |
| `HP/hp-wmi-keyboard` | HP single-zone RGB keyboard light (`hp::kbd_backlight`, needs the [hp-wmi-fan-and-backlight-control](https://github.com/TUXOV/hp-wmi-fan-and-backlight-control) module), with effects | HP Victus 16-r0xxx |
| `HP/hp-wmi-keyboard-json` | The same light as `HP/hp-wmi-keyboard`, as a JSON plugin: nothing to build. Install one of the two (with both, the C++ one takes the light) | HP Victus 16-r0xxx (8BBD), module 0.0.4 |
| `HP/hp-wmi-keyboard-zones` | HP four-zone RGB keyboards (`hp::kbd_zoned_backlight-*`, same module) | no |
| `HP/hp-wmi-rgb-zones` | HP four-zone keyboards with older copies of that module (`rgb_zones`) | no |

## Writing one

Most laptops need no C++: if the kernel driver offers the fans as hwmon files or the keyboard light in
`/sys/class/leds`, a plugin is one JSON file, and `solwind plugin probe` drafts it from your laptop. The guide (which
kind you need, every field, how to test it safely, how to send it) is
[docs/PLUGINS.md](https://github.com/Solwind-app/Solwind/blob/main/docs/PLUGINS.md) in the Solwind repository.

- **JSON:** `<Brand>/<name>/<name>.plugin.json`, nothing to build.
- **C++:** `<Brand>/<name>/` with a `CMakeLists.txt` calling `solwind_plugin()`, a `Plugin.cpp` and `plugin.json.in`,
  against the SDK installed with Solwind (`<prefix>/include/solwind`). For keyboards with a protocol of their own and
  for fans behind a service of their own. Not for fan files in `/sys`: only Solwind's fan helper writes those, and it
  runs JSON plugins only:

  ```sh
  cmake -S HP/hp-wmi-keyboard -B build -DCMAKE_PREFIX_PATH=/usr/local && cmake --build build
  solwind plugin install --source . HP/hp-wmi-keyboard
  ```

Plugins only read and write what a driver or a fan service offers; the safety rules stay in Solwind. Send yours as a
pull request: [CONTRIBUTING.md](CONTRIBUTING.md). A maintainer approves it before it gets into the catalog.

## Thanks

These plugins only use what others built: [NBFC-Linux](https://github.com/nbfc-linux/nbfc-linux), [hp-wmi-fan-and-backlight-control](https://github.com/TUXOV/hp-wmi-fan-and-backlight-control) by TUXOV and the kernel's `hp-wmi` developers, [msi-ec](https://github.com/BeardOverflow/msi-ec) by BeardOverflow and its contributors, the `msi-wmi-platform` fan curve patches by Armin Wolf and Antheas Kapenekakis, and [OpenRGB](https://openrgb.org). None of them is included here, and none of them made or supports these plugins.

## License

GPL-3.0 (see LICENSE), like Solwind.
