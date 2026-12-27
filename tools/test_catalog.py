#!/usr/bin/env python3
"""tools/catalog.py against a repository, keys and a home folder of its own, read by the real solwind-plugin:
SOLWIND_PLUGIN=<solwind-plugin> tools/test_catalog.py"""
import json
import os
import pathlib
import shutil
import subprocess
import tempfile
import time
import unittest

TOOL = os.environ.get("SOLWIND_PLUGIN", "/usr/local/lib/solwind/solwind-plugin")
HERE = pathlib.Path(__file__).resolve().parent


def keyboard(name, version="1.0.0"):
    return json.dumps({"solwind": 1, "id": name, "kind": "keyboard", "version": version, "description": f"The light of {name}",
                       "keyboard": {"backend": "led-mono", "lights": "named", "name": "x::kbd_backlight"}})


class Catalog(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.d = pathlib.Path(d.name)
        self.env = {**{k: v for k, v in os.environ.items() if not k.startswith(("XDG_", "GIT_"))}, "HOME": str(self.d / "home"),
                    "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@invalid",
                    "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@invalid"}
        self.sh("git", "init", "-q", "--bare", "-b", "main", "server")
        for k in ("uploadpack.allowFilter", "uploadpack.allowAnySHA1InWant"):       # (as GitHub does)
            self.sh("git", "-C", "server", "config", k, "true")
        self.sh("git", "init", "-q", "-b", "main", "work")
        self.work = self.d / "work"
        self.git("remote", "add", "origin", str(self.d / "server"))
        shutil.copytree(HERE, self.work / "tools", ignore=shutil.ignore_patterns("__pycache__"))
        for k in ("ours", "theirs"):
            self.sh("ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", k, "-f", str(self.d / k))
        # Solwind as it is installed: the catalog it came with, and the keys
        app = self.d / "app"
        app.mkdir()
        (app / "catalog-signers").write_text('catalog@solwind namespaces="plugin-catalog@solwind" ' + (self.d / "ours.pub").read_text())
        (app / "plugin-catalog.json").write_text(json.dumps({"version": 1, "repository": f"file://{self.d}/server", "plugins": []}))
        self.plugin("HP/one")
        self.plugin("HP/two")
        self.push("two plugins")

    def sh(self, *args, data=None, code=0):
        r = subprocess.run(args, cwd=self.d, env=self.env, input=data, capture_output=True, text=True)
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def git(self, *args):
        return self.sh("git", "-C", "work", *args).strip()

    def plugin(self, name, version="1.0.0", **listing):
        f = self.work / name / (name.split("/")[1] + ".plugin.json")
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(keyboard(name, version))
        self.listing(name, **listing)

    def listing(self, name, **more):
        f = self.work / "catalog" / f"{name}.json"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps({"fits": {"vendors": ["HP"]}, **more}))

    def push(self, message):
        self.git("add", "-A")
        self.git("commit", "-qm", message)
        self.git("push", "-q", "origin", "main")
        return self.git("rev-parse", "HEAD")

    def publish(self, answer="yes\n", key="ours", code=0):
        return self.sh("python3", str(self.work / "tools/catalog.py"), "publish", "--tool", TOOL, "--key", str(self.d / key),
                       "--signers", str(self.d / "app/catalog-signers"), "--repository", f"file://{self.d}/server",
                       data=answer, code=code)

    def client(self, *args, code=0):
        return self.sh(TOOL, "--catalog", str(self.d / "app/plugin-catalog.json"), *args, code=code)

    def commits(self):
        """{plugin: commit} as published"""
        return {p["id"]: p["commit"] for p in json.loads(self.sh("git", "-C", "server", "show", "catalog:catalog.json"))["plugins"]}

    def test_a_new_plugin_reaches_a_solwind_that_is_installed(self):
        self.assertNotIn("HP/one", self.client("list"))                      # nothing published yet
        self.assertIn("new      HP/one", self.publish())
        self.client("install", "HP/one")
        self.assertTrue((self.d / "home/.local/share/solwind/plugins/HP/one.plugin.json").is_file())
        self.plugin("Acer/three")
        self.push("a third one")
        self.publish()
        self.client("install", "Acer/three")                                 # the same Solwind, a moment later
        self.plugin("HP/one", "1.1.0")
        self.push("a better one")
        self.publish()
        self.assertIn("Installed HP/one", self.client("update"))
        self.assertIn("1.1.0", (self.d / "home/.local/share/solwind/plugins/HP/one.plugin.json").read_text())

    def test_only_what_changed_is_an_update(self):
        first = self.git("rev-parse", "HEAD")
        self.publish()
        self.assertEqual(self.commits(), {"HP/one": first, "HP/two": first})
        (self.work / "README.md").write_text("x")
        self.push("a readme")
        self.assertIn("Nothing new", self.publish())
        self.listing("HP/two", tested="a laptop")
        self.push("somebody tested it")
        self.assertIn('HP/two tested: null -> "a laptop"', self.publish())
        self.assertEqual(self.commits(), {"HP/one": first, "HP/two": first})
        self.plugin("HP/one", "2.0.0")
        second = self.push("two")
        self.publish()
        self.assertEqual(self.commits(), {"HP/one": second, "HP/two": first})
        shutil.rmtree(self.work / "HP/two")
        (self.work / "catalog/HP/two.json").unlink()
        self.push("gone")
        self.assertIn("removed  HP/two", self.publish())
        self.assertEqual(self.commits(), {"HP/one": second})

    def test_only_what_is_merged(self):
        self.plugin("HP/mine")
        self.git("add", "-A")
        self.git("commit", "-qm", "not pushed")
        self.publish()
        self.assertEqual(set(self.commits()), {"HP/one", "HP/two"})

    def test_not_published(self):
        def server():
            return self.sh("git", "-C", "server", "for-each-ref", "refs/heads/catalog")
        self.assertIn("nothing published", self.publish(answer="no\n", code=1))
        self.assertIn("nothing published", self.publish(answer="", code=1))
        self.assertIn("Solwind wouldn't take it", self.publish(key="theirs", code=1))
        self.assertEqual(server(), "")
        self.plugin("HP/four", needs="soon")
        self.push("what Solwind can't read")
        self.assertIn("Solwind can't read this catalog", self.publish(code=1))
        self.listing("HP/four", fits={"vendor": ["HP"]})
        self.push("a kind of fits that isn't one")
        self.assertIn("fits takes drivers, hwmon, leds, paths, programs, vendors", self.publish(code=1))
        self.listing("HP/four", run="x")
        self.push("a key that isn't one")
        self.assertIn("nothing else", self.publish(code=1))
        (self.work / "catalog/HP/four.json").unlink()
        self.push("no listing")
        self.assertIn("HP/four: no catalog/HP/four.json", self.publish(code=1))
        self.assertEqual(server(), "")

    def test_drivers(self):
        """Checked here: a Solwind that doesn't know them yet leaves them unread, a later one would refuse the whole catalog"""
        fine = {"hwmon": "a_driver", "files": ["pwm1_enable"]}
        for wrong in ({}, [], fine, ["a_driver"], [{}], [{"hwmon": ""}], [{"hwmon": "a/b"}], [{"hwmon": 1}], [{"files": ["x"]}],
                      [{**fine, "files": []}], [{**fine, "files": "x"}], [{**fine, "files": ["../x"]}], [{**fine, "run": "x"}],
                      [{"path": "/etc/passwd"}], [{"path": "/sys/../etc"}], [{"path": "/sys/x", "files": ["y"]}], [fine, {"path": 1}]):
            self.listing("HP/one", fits={"drivers": wrong})
            self.push(f"wrong: {wrong}")
            self.assertIn("catalog/HP/one.json: drivers takes", self.publish(code=1), wrong)
        self.listing("HP/one", fits={"drivers": [fine, {"hwmon": "another"}, {"path": "/sys/devices/platform/x"}]})
        self.push("right")
        self.assertIn("new      HP/one", self.publish())
        self.assertIn("HP/one", self.client("list"))

    def test_everything_is_shown(self):
        self.plugin("Acer/new", tested="on nothing", needs="1.0.0")
        self.push("new")
        shown = self.publish(answer="no\n", code=1)
        for what in ("Acer/new", "Acer/new/new.plugin.json", "on nothing", '"vendors": ["HP"]', "The light of Acer/new", '"1.0.0"'):
            self.assertIn(what, shown)

    def test_nothing_hidden(self):
        """What git would show differently than it is, or give the check but not the users (or the other way round)"""
        def hidden(path, make, says):
            f = self.work / path
            make(f)
            self.push(path)
            self.assertIn(says, self.publish(code=1))
            f.unlink()
            self.push("gone")
        hidden("HP/one/.gitattributes", lambda f: f.write_text("CMakeLists.txt export-ignore\n.gitattributes export-ignore\n"), ".gitattributes")
        hidden(".gitattributes", lambda f: f.write_text("*.cpp -diff\n"), ".gitattributes")
        hidden("HP/one/link", lambda f: f.symlink_to("/etc/passwd"), "HP/one/link")
        hidden("HP/one/data", lambda f: f.write_bytes(b"\x7fELF\0\1"), "HP/one/data")
        hidden("HP/one/latin", lambda f: f.write_bytes(b"\xff\xfe"), "HP/one/latin")
        hidden("HP/one/a.cpp", lambda f: f.write_text("ok(); // \u202e;)(live"), "HP/one/a.cpp")
        hidden("HP/one/b.cpp", lambda f: f.write_text("evil();\x1b[1A\x1b[2K"), "HP/one/b.cpp")
        self.assertIn("Published", self.publish())

    def test_a_branch_somebody_else_changed(self):
        self.publish()
        self.git("fetch", "-q", "origin", "catalog")
        self.git("checkout", "-q", "FETCH_HEAD")
        f = self.work / "catalog.json"
        f.write_text(f.read_text().replace("HP/one", "HP/bad"))
        self.git("commit", "-qam", "theirs")
        self.git("push", "-q", "origin", "HEAD:catalog")
        self.git("checkout", "-q", "main")
        self.assertIn("isn't trusted", self.client("list"))
        self.assertIn("isn't signed with a key", self.publish(code=1))
        self.git("push", "-q", "origin", ":catalog")
        self.publish()                                                       # (no Solwind saw the one that is gone)
        self.assertIn("HP/one", self.client("list"))

    def test_the_branch_is_lost(self):
        """Started over on the same day: still newer than what everybody has"""
        def serial():
            return json.loads(self.sh("git", "-C", "server", "show", "catalog:catalog.json"))["serial"]
        self.publish()
        self.client("list")
        before = serial()
        self.git("push", "-q", "origin", ":catalog")
        time.sleep(1.1)
        self.publish()
        self.assertGreater(serial(), before)

    def test_check(self):
        run = [str(self.work / "tools/catalog.py"), "check", "--tool", TOOL]
        self.assertIn("2 plugins", self.sh("python3", *run))
        # One for a newer Solwind can't be tried with this one: said, not taken for a mistake
        self.listing("HP/two", needs="999.0")
        f = self.work / "HP/two/two.plugin.json"
        f.write_text(f.read_text().replace('"lights"', '"brighter": 1, "lights"'))
        self.push("for a newer Solwind")
        out = self.sh("python3", *run)
        self.assertIn("1 plugins", out)
        self.assertIn("NOT TRIED, this Solwind is too old for them", out)
        self.assertIn("HP/two", out)
        f = self.work / "HP/one/one.plugin.json"
        f.write_text(f.read_text().replace("led-mono", "LED!"))
        self.git("commit", "-qam", "a plugin that isn't valid")
        self.assertIn("HP/one", self.sh("python3", *run, code=1))


if __name__ == "__main__":
    unittest.main()
