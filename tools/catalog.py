#!/usr/bin/env python3
"""Solwind's plugin catalog: checks what this repository holds, and publishes it signed.

  tools/catalog.py check                         every plugin has its listing, and is valid (HEAD; also the CI). One
                                                 that needs a newer Solwind than the one it runs with is named, not tried
  tools/catalog.py publish --key <key.pub>       what is merged into main, signed, to the branch `catalog`

The catalog is made from the plugins themselves (id, kind, description) and catalog/<Brand>/<name>.json (which laptops
it fits, where it was tested, the oldest Solwind it needs), with the commit of main each plugin is at. Solwind takes a
published one only if it is signed with a key in its catalog-signers and has a higher number than the one it has, so
signing is the last look: publish shows what changed since the last time and asks.
"""
import argparse
import concurrent.futures
import datetime
import hashlib
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import tarfile
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPOSITORY = "https://github.com/Solwind-app/Solwind-plugins.git"
# The same in Solwind's backend/src/cli/CatalogStore.cpp, which reads it
BRANCH, JSON, SIGNATURE = "catalog", "catalog.json", "catalog.json.sig"
PURPOSE, SIGNER = "plugin-catalog@solwind", "catalog@solwind"
LISTING_KEYS = {"fits", "tested", "needs"}
FITS_KEYS = {"programs", "paths", "vendors", "hwmon", "leds", "drivers"}


def stop(message):
    sys.exit(f"catalog.py: {message}")


def git(*args, data=None, ok=True):
    r = subprocess.run(["git", "-C", ROOT, *args], input=data, capture_output=True)
    if r.returncode == 0:
        return r.stdout
    if ok:
        stop(f"git {args[0]}: {r.stderr.decode().strip()}")
    return None


def line(*args, **kw):
    out = git(*args, **kw)
    return None if out is None else out.decode().strip()


# Control characters and the invisible ones that change how a line reads (a terminal and a web page hide them)
UNSEEN = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff]")


def unseen(ref):
    """[files that aren't what they look like]: whoever approves and signs reads the changes, so there must be nothing in
    them that git or the screen leaves out. Attributes can hide a file from a diff, or give another one to the check than
    to the users."""
    wrong = []
    for entry in git("ls-tree", "-r", "-z", ref).decode(errors="replace").split("\0")[:-1]:
        (mode, _, blob), path = entry.split("\t", 1)[0].split(), entry.split("\t", 1)[1]
        if UNSEEN.search(path) or "\ufffd" in path or path.split("/")[-1] == ".gitattributes" or mode not in ("100644", "100755"):
            wrong.append(f"{path!r}: only plain files, no links, submodules or .gitattributes")
            continue
        try:
            if UNSEEN.search(git("cat-file", "blob", blob).decode()):
                wrong.append(f"{path}: has characters nobody can see")
        except UnicodeDecodeError:
            wrong.append(f"{path}: isn't text")
    return wrong


def tree_of(ref, folder):
    """The repository as it is at ref, in a folder of its own: what is looked at is what is published."""
    if wrong := unseen(ref):
        stop("\n  ".join(["this can't be published:", *wrong]))
    with tarfile.open(fileobj=io.BytesIO(git("archive", "--format=tar", ref))) as t:
        t.extractall(folder, filter="data")
    return pathlib.Path(folder)


# ---------- the catalog ----------

def plugin_file(folder):
    f = folder / f"{folder.name}.plugin.json"
    return f if f.is_file() else None


def are_drivers(drivers):
    """fits.drivers, by the rule of parseDriver in Solwind's backend/src/cli/Catalog.cpp. Here too, because the Solwind
    asked below may be one that doesn't know them (1.2.0) and leaves them unread, and a later one uses none of a catalog
    with a wrong one in it."""
    def name(s):
        return isinstance(s, str) and s != "" and "/" not in s

    def driver(d):
        if not isinstance(d, dict):
            return False
        if "path" in d:
            return len(d) == 1 and isinstance(d["path"], str) and d["path"].startswith("/sys/") and ".." not in d["path"]
        return d.keys() <= {"hwmon", "files"} and name(d.get("hwmon")) and ("files" not in d or some(d["files"], name))

    def some(v, ok):
        return isinstance(v, list) and v != [] and all(map(ok, v))
    return some(drivers, driver)


def entries(tree):
    """[the catalog's entries without their commits], [what is wrong]"""
    wrong, found = [], []
    plugins = {f"{d.parent.name}/{d.name}" for d in tree.glob("*/*") if d.is_dir() and plugin_file(d)}
    listed = {str(f.relative_to(tree / "catalog").with_suffix("")) for f in (tree / "catalog").glob("*/*.json")}
    wrong += [f"{i}: no catalog/{i}.json (which laptops it fits)" for i in sorted(plugins - listed)]
    wrong += [f"catalog/{i}.json: there is no plugin {i}" for i in sorted(listed - plugins)]
    for i in sorted(plugins & listed):
        try:
            plugin = json.loads(plugin_file(tree / i).read_text())
            listing = json.loads((tree / "catalog" / f"{i}.json").read_text())
        except ValueError as e:
            wrong.append(f"{i}: {e}")
            continue
        if plugin.get("id") != i:
            wrong.append(f"{i}: its file says it is {plugin.get('id')}")
        if not plugin.get("description"):
            wrong.append(f"{i}: no description")
        if "fits" not in listing or listing.keys() - LISTING_KEYS:
            wrong.append(f"catalog/{i}.json: takes fits (needed), tested and needs, nothing else")
        elif not isinstance(listing["fits"], dict) or listing["fits"].keys() - FITS_KEYS:
            wrong.append(f"catalog/{i}.json: fits takes {', '.join(sorted(FITS_KEYS))}")
        elif "drivers" in listing["fits"] and not are_drivers(listing["fits"]["drivers"]):
            wrong.append(f"catalog/{i}.json: " 'drivers takes {"hwmon": "<name>", "files": ["<file>", ...]} (files optional) or {"path": "/sys/..."}')
        e = {"id": i, "kind": plugin.get("kind"), "description": plugin.get("description"), **listing}
        if extra := sorted(f.name for f in (tree / i).iterdir() if f != plugin_file(tree / i)):
            wrong.append(f"{i}: a plugin is one file, its .plugin.json; not {', '.join(extra)}")
        # The checksum says that Solwind's fan helper runs it (what it has is compared with it): not one for a fan service
        if "service" not in (plugin.get("fan") or {}):
            e["sha256"] = hashlib.sha256(plugin_file(tree / i).read_bytes()).hexdigest()
        elif "needs" not in listing:
            wrong.append(f"catalog/{i}.json: a plugin for a fan service needs \"needs\", at least 1.3.0 (with neither that nor a checksum Solwind takes it for a C++ one)")
        found.append(e)
    return found, wrong


def commit_of(plugin, ref, before):
    """The commit of main a plugin is installed at: the one published before while its files are the same, so that
    nobody gets an update without one."""
    files = line("rev-parse", f"{ref}:{plugin}")
    last = line("log", "-1", "--format=%H", ref, "--", plugin)
    for c in (before, last):
        if c and line("rev-parse", "--verify", "--quiet", f"{c}:{plugin}", ok=False) == files:
            return c
    return line("rev-parse", f"{ref}^{{commit}}")


def catalog(tree, ref, before, repository):
    found, wrong = entries(tree)
    if wrong:
        stop("\n  ".join(["this can't be published:", *wrong]))
    old = {p["id"]: p["commit"] for p in before["plugins"]} if before else {}
    now = datetime.datetime.now(datetime.timezone.utc)
    return {
        "version": 1,
        # Higher every time; from the clock, so that it goes on even if the branch is lost
        "serial": max((before or {}).get("serial", 0) + 1, int(now.timestamp())),
        "date": now.date().isoformat(),
        "repository": repository,
        "plugins": [{**e, "commit": commit_of(e["id"], ref, old.get(e["id"]))} for e in found],
    }


# ---------- Solwind's side ----------

def find_tool(given):
    for t in [given] if given else ["/usr/local/lib/solwind/solwind-plugin", "/usr/lib/solwind/solwind-plugin"]:
        if os.access(t, os.X_OK):
            return str(pathlib.Path(t).resolve())
    stop("solwind-plugin isn't there: install Solwind, or --tool <solwind-plugin>")


def solwind_plugin(tool, home, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("XDG_")}
    return subprocess.run([tool, *args], env={**env, "HOME": str(home)}, stdin=subprocess.DEVNULL, capture_output=True, text=True)


def read_by_solwind(tool, text, count):
    """Solwind reads it as a whole or not at all: asked before anybody gets it. The plugins this one is too old for."""
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d, JSON)
        f.write_bytes(text)
        r = solwind_plugin(tool, d, "--catalog", str(f), "list", "--json")
        if r.returncode != 0:
            stop(f"Solwind can't read this catalog: {r.stderr.strip()}")
        plugins = json.loads(r.stdout)["plugins"]
        if len(plugins) != count:
            stop("Solwind leaves some of the plugins out (a kind it doesn't know?)")
        return {p["id"] for p in plugins if p.get("needs")}


def install_from(tool, tree, plugin):
    """Installs it into an empty home as a user would, which checks it."""
    with tempfile.TemporaryDirectory() as home:
        r = solwind_plugin(tool, home, "install", "--source", str(tree), plugin)
        return None if r.returncode == 0 else f"{plugin}: {(r.stderr or r.stdout).strip()}"


# ---------- the commands ----------

def check(args):
    tool = find_tool(args.tool)
    with tempfile.TemporaryDirectory() as d:
        tree = tree_of("HEAD", d)
        c = catalog(tree, "HEAD", None, REPOSITORY)
        newer = read_by_solwind(tool, json.dumps(c).encode(), len(c["plugins"]))
        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            failed = [f for f in pool.map(lambda p: install_from(tool, tree, p["id"]), [p for p in c["plugins"] if p["id"] not in newer]) if f]
    if failed:
        stop("\n".join(failed))
    print(f"{len(c['plugins']) - len(newer)} plugins: listed, valid, installed into an empty home")
    if newer:
        print(f"NOT TRIED, this Solwind is too old for them (tools/ci.sh <folder> <a Solwind checkout> does): {', '.join(sorted(newer))}")


def verified(text, signature, signers):
    with tempfile.NamedTemporaryFile() as s:
        s.write(signature)
        s.flush()
        return subprocess.run(["ssh-keygen", "-Y", "verify", "-f", signers, "-I", SIGNER, "-n", PURPOSE, "-s", s.name],
                              input=text, capture_output=True).returncode == 0


def published(signers):
    """The commit and the catalog on the branch now; (None, None): nothing was published yet"""
    if not line("ls-remote", "origin", f"refs/heads/{BRANCH}"):
        return None, None
    git("fetch", "--quiet", "origin", f"+refs/heads/{BRANCH}:refs/remotes/origin/{BRANCH}")
    at = f"refs/remotes/origin/{BRANCH}"
    text, signature = git("show", f"{at}:{JSON}", ok=False), git("show", f"{at}:{SIGNATURE}", ok=False)
    if not text or not signature or not verified(text, signature, signers):
        stop(f"the catalog on the branch {BRANCH} isn't signed with a key Solwind knows. Somebody else changed it: see\n"
             f"  git log -p origin/{BRANCH}\nNo Solwind uses it. To start over, delete that branch on GitHub.")
    return line("rev-parse", at), json.loads(text)


def changes(new, old):
    """What somebody gets who updates: [(text, diff arguments or None)]"""
    was = {p["id"]: p for p in old["plugins"]} if old else {}
    out = []
    for p in new["plugins"]:
        o = was.pop(p["id"], None)
        if o is None:
            empty = line("hash-object", "-t", "tree", "/dev/null")
            out.append((f"new      {p['id']}  {p['commit'][:12]}", [empty, p["commit"], "--", p["id"]]))
        elif o["commit"] != p["commit"]:
            out.append((f"changed  {p['id']}  {o['commit'][:12]} -> {p['commit'][:12]}", [o["commit"], p["commit"], "--", p["id"]]))
        shown = lambda e, k: json.dumps((e or {}).get(k), ensure_ascii=False)
        for k in sorted(p.keys() | (o or {}).keys()):
            if k not in ("id", "commit", "sha256") and shown(p, k) != shown(o, k):
                out.append((f"         {p['id']} {k}: " + (f"{shown(o, k)} -> " if o else "") + shown(p, k), None))
    return out + [(f"removed  {i}", None) for i in was]


# (as it is, whatever this computer's git is set to)
DIFF = ("diff", "--text", "--no-ext-diff", "--no-textconv")


def ask(what):
    for text, diff in what:
        print(text)
        if diff:
            print(git(*DIFF, "--stat", *diff).decode().rstrip())
    print("\nWhoever updates gets this on their laptop.")
    while True:
        try:
            a = input("Type diff to read it, yes to sign and publish it: ").strip().lower()
        except EOFError:
            a = ""
        if a == "diff":
            for _, diff in what:
                if diff:
                    subprocess.run(["git", "-C", ROOT, *DIFF, *diff])
        elif a == "yes":
            return
        else:
            stop("nothing published")


def publish(args):
    tool = find_tool(args.tool)
    signers = args.signers or str(pathlib.Path(tool).parents[2] / "share/solwind/catalog-signers")
    if not os.path.isfile(signers):
        stop(f"{signers} isn't there: --signers <Solwind's catalog-signers>")
    git("fetch", "--quiet", "origin", "main")
    ref = line("rev-parse", "FETCH_HEAD")
    parent, old = published(signers)
    with tempfile.TemporaryDirectory() as d:
        new = catalog(tree_of(ref, d), ref, old, args.repository)
    what = changes(new, old)
    if not what:
        print("Nothing new since the last one")
        return
    text = (json.dumps(new, indent=2, ensure_ascii=False) + "\n").encode()
    newer = read_by_solwind(tool, text, len(new["plugins"]))
    if newer:
        print(f"For a newer Solwind than this one, so everybody with this one keeps the version it came with: {', '.join(sorted(newer))}")
    ask(what)
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d, JSON)
        f.write_bytes(text)
        # (it asks for the key's password itself, or the ssh agent has it)
        if subprocess.run(["ssh-keygen", "-Y", "sign", "-f", args.key, "-n", PURPOSE, str(f)]).returncode != 0:
            stop("not signed, nothing published")
        signature = pathlib.Path(d, SIGNATURE).read_bytes()
    if not verified(text, signature, signers):
        stop(f"Solwind wouldn't take it: the key isn't in {signers}. Nothing published")
    blobs = [(JSON, text), (SIGNATURE, signature)]
    listing = "".join(f"100644 blob {line('hash-object', '-w', '--stdin', data=data)}\t{name}\n" for name, data in blobs)
    commit = line("commit-tree", line("mktree", data=listing.encode()), *(["-p", parent] if parent else []),
                  "-m", f"Catalog {new['serial']}")
    git("push", "--quiet", "origin", f"{commit}:refs/heads/{BRANCH}")
    print(f"Published: number {new['serial']}, {len(new['plugins'])} plugins")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    for name, run in (("check", check), ("publish", publish)):
        s = sub.add_parser(name)
        s.set_defaults(run=run)
        s.add_argument("--tool", help="solwind-plugin (default: the installed one)")
        if run is publish:
            s.add_argument("--key", required=True, help="the signing key: its .pub file with the key in the ssh agent, or the private one")
            s.add_argument("--signers", help="Solwind's catalog-signers (default: the installed one)")
            s.add_argument("--repository", default=REPOSITORY, help=argparse.SUPPRESS)   # (the tests)
    args = p.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
