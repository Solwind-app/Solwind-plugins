# Sending a plugin

How to write and try one is in Solwind's [docs/PLUGINS.md](https://github.com/Solwind-app/Solwind/blob/main/docs/PLUGINS.md). To send it:

1. Fork this repository. Add the plugin, and one small file that says which laptops it is for:

   ```
   <Brand>/<name>/<name>.plugin.json     the plugin, nothing else in its folder
   catalog/<Brand>/<name>.json           its place in the catalog
   ```

   ```json
   {
       "fits": { "vendors": ["<part of sys_vendor>"], "paths": ["/sys/devices/platform/<the driver's device>"] },
       "tested": "<the model it was tested on; leave it out if nobody did>",
       "needs": "<the oldest Solwind it works with, like 1.3.0; leave it out for any>"
   }
   ```

   `fits` is how `solwind plugins` says it fits a laptop. Every kind listed must match one of its entries: `vendors`
   (in `/sys/class/dmi/id/sys_vendor`, any case), `paths` (exists under `/sys/`), `programs` (on PATH), `hwmon`
   (a driver's name in `/sys/class/hwmon/*/name`), `leds` (`[{"name": "<light, * allowed>", "driver": "<its driver, optional>"}]`),
   `drivers` (below). The name and description come from the plugin itself. Raise its `version` when you change it.

   `drivers` is for a plugin that runs with one driver or another, or whose driver has the files it needs only in some
   kernels. Each entry is a `hwmon` name with the `files` that must be in its folder (optional), or a `path` under `/sys/`:

   ```json
   "drivers": [ { "hwmon": "<a driver's name>", "files": ["pwm1_enable", "<another file>"] }, { "path": "/sys/devices/platform/<the other driver's file>" } ]
   ```

   Solwind 1.2.0 doesn't know `drivers`: it goes by the other kinds, and where they match it doesn't say whether the plugin fits.

   Add its driver and boards to [HARDWARE.md](HARDWARE.md) too, with links to where you know them from.

   Only plain text files: no binaries, links, `.gitattributes` or invisible characters. Whoever approves it has to see
   everything in it.

2. Open a pull request and fill in the form. A check reads every plugin and the new list with the newest released
   Solwind (one that `needs` a newer Solwind can't be tried by it, and the check says so: try that one against a Solwind
   checkout); the same on your computer: `tools/ci.sh ~/solwind-ci` (against a Solwind checkout of yours:
   `tools/ci.sh ~/solwind-ci <folder>`).

3. A maintainer reads it and approves it: nothing outside the driver's files is written, the lowest speed is safe, every
   way out (quit, crash, an error halfway) leaves the fans on automatic, and `trust` matches what was really tested.

4. Once it is merged and the catalog is published, everybody has it: `solwind plugins` shows it within an hour, without
   a new Solwind.

An untested plugin is welcome: it only reads until someone tests it.

# For maintainers

**Approving.** Read the whole change. A plugin has no code, but it says which files get which values, and for fans it is root's
helper that writes them. `.github/CODEOWNERS` lists who can approve; GitHub doesn't let anybody approve their own pull request.

**Publishing.** Merging alone gives nothing to anybody. On your own computer, with Solwind installed:

```sh
tools/catalog.py publish --key ~/.ssh/solwind-catalog
```

It takes what is on `main` on GitHub, shows what changed since the last time (type `diff` to read it), asks, signs it,
and pushes it to the branch `catalog`. Every plugin keeps its commit while its files are the same, so only what changed
is an update.

**The key.** Solwind takes only a catalog signed with a key in its
[catalog-signers](https://github.com/Solwind-app/Solwind/blob/main/catalog-signers). It isn't a GitHub key and never goes to
GitHub: with the GitHub account alone nobody can publish. Give it a password, and keep a copy somewhere safe.

```sh
ssh-keygen -t ed25519 -f ~/.ssh/solwind-catalog -C solwind-catalog
```

The line for `catalog-signers`: `catalog@solwind namespaces="plugin-catalog@solwind" ` and then the first two words of
`~/.ssh/solwind-catalog.pub`. Another maintainer who may publish gets a line of their own. A key only works for the
Solwind versions that have its line, so add a new one a release before you need it. A lost key: take its line out and
release a new Solwind; until people update, the old key still counts for them.
