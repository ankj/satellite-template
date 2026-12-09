#!/usr/bin/env python3
"""Check this repo against ankj/satellite-template and pull in template updates.

Repos made from a GitHub template get a one-time copy; later template changes
never reach them on their own. This script closes that gap.

The template ships `.template/manifest.json`: its version and a SHA-256 for
every template-owned file. A repo keeps the manifest of the version it last
synced, so the script can tell three cases apart for each file:

  untouched here   (local hash == hash recorded at last sync) -> safe to replace
  changed here     (local hash differs)                        -> never overwritten;
                                                                  the new template
                                                                  version is written
                                                                  next to it as
                                                                  <path>.template-new
  new in template  (not in the local manifest)                 -> added, unless a
                                                                  different file
                                                                  already sits there

Usage:
  python3 scripts/template-sync.py --check   # exit 0 current, 10 behind, 2 error
  python3 scripts/template-sync.py --apply   # update files, rewrite local manifest

A repo can opt out of template files it doesn't need (say, the hub-messaging
commands in a repo that isn't a satellite): list their paths, one per line, in
`.template/exclude`. Lines starting with # are comments; shell-style wildcards work.

Run --check at session start (coordination poll, step 0). If it reports drift,
run --apply, review any *.template-new files, and commit
"Template sync vX -> vY".
"""
import argparse
import fnmatch
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

import os

TEMPLATE_REPO = os.environ.get("TEMPLATE_SYNC_SOURCE", "https://github.com/ankj/satellite-template")
MANIFEST = pathlib.Path(".template/manifest.json")
EXCLUDE = pathlib.Path(".template/exclude")


def sha256(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fetch_template(dest: pathlib.Path) -> pathlib.Path:
    subprocess.run(
        ["git", "clone", "--quiet", "--depth", "1", TEMPLATE_REPO, str(dest)],
        check=True,
    )
    return dest


def load(path: pathlib.Path) -> dict:
    return json.loads(path.read_text()) if path.exists() else {"template_version": 0, "files": {}}


def excluded(root: pathlib.Path) -> list:
    path = root / EXCLUDE
    if not path.exists():
        return []
    return [ln.strip() for ln in path.read_text().splitlines() if ln.strip() and not ln.strip().startswith("#")]


def plan(upstream: dict, local: dict, root: pathlib.Path):
    """Yield (action, path) for every template-owned file this repo hasn't opted out of."""
    skip = excluded(root)
    for rel, up_hash in sorted(upstream["files"].items()):
        if any(fnmatch.fnmatch(rel, pat) for pat in skip):
            continue
        here = root / rel
        recorded = local["files"].get(rel)
        if here.exists() and sha256(here) == up_hash:
            continue  # already identical
        if recorded == up_hash and here.exists():
            continue  # template unchanged since last sync; keep this repo's version
        if not here.exists():
            yield ("add", rel)
        elif recorded is not None and sha256(here) == recorded:
            yield ("update", rel)
        else:
            yield ("conflict", rel)  # changed here, or present before sync began


def main() -> int:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    root = pathlib.Path.cwd()
    local = load(root / MANIFEST)
    with tempfile.TemporaryDirectory() as tmp:
        try:
            tpl = fetch_template(pathlib.Path(tmp) / "tpl")
        except subprocess.CalledProcessError as exc:
            print(f"template-sync: cannot fetch {TEMPLATE_REPO}: {exc}", file=sys.stderr)
            return 2
        upstream = load(tpl / MANIFEST)
        have, want = local.get("template_version", 0), upstream.get("template_version", 0)
        actions = list(plan(upstream, local, root))

        if have >= want and not actions:
            print(f"template-sync: current (template v{want}).")
            return 0

        print(f"template-sync: this repo is on template v{have}; template is v{want}.")
        for action, rel in actions:
            print(f"  {action:8} {rel}")
        if args.check:
            print("Run: python3 scripts/template-sync.py --apply")
            return 10

        conflicts = []
        for action, rel in actions:
            src, dst = tpl / rel, root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            if action in ("add", "update"):
                shutil.copy2(src, dst)
            else:
                shutil.copy2(src, dst.with_name(dst.name + ".template-new"))
                conflicts.append(rel)
        (root / MANIFEST).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(tpl / MANIFEST, root / MANIFEST)

    print(f"template-sync: applied template v{want}.")
    if conflicts:
        print("Merge by hand (your version kept; template version beside it as *.template-new):")
        for rel in conflicts:
            print(f"  {rel}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
