#!/usr/bin/env python3
"""Regenerate .template/manifest.json in ankj/satellite-template itself.

Run in the template repo on every release, after bumping TEMPLATE_VERSION in
TEMPLATE-CHANGELOG.md. The manifest lists the template-owned files (the shared
infrastructure every repo inherits) with their SHA-256, so repos made from the
template can tell untouched files from ones they changed (scripts/template-sync.py).

Per-project files (README.md, CLAUDE.md, memory/, inbox/, outbox/, vault/) are
NOT template-owned: each repo fills them in, so sync never touches them.
"""
import hashlib
import json
import pathlib
import re

OWNED = [
    "AGENTS.md",
    "TEMPLATE-CHANGELOG.md",
    ".claude/commands/coordination-poll.md",
    ".claude/commands/send-to-pkm.md",
    ".claude/commands/start.md",
    ".claude/commands/wrap-up.md",
    ".github/labels.json",
    ".github/workflows/handoff-doorbell.yml",
    ".github/workflows/labels-sync.yml",
    ".github/workflows/notify-pkm.yml",
    ".github/workflows/template-drift.yml",
    "docs/adversarial-review.md",
    "docs/agent-coordination.md",
    "routines/coordination-doorbell.md",
    "scripts/doorbell-lock.sh",
    "scripts/template-sync.py",
]
OWNED_DIRS = [".github/ISSUE_TEMPLATE"]


def main() -> None:
    root = pathlib.Path(__file__).resolve().parent.parent
    version = int(re.search(r"TEMPLATE_VERSION:\s*(\d+)", (root / "TEMPLATE-CHANGELOG.md").read_text()).group(1))
    paths = list(OWNED)
    for d in OWNED_DIRS:
        paths += sorted(str(p.relative_to(root)) for p in (root / d).glob("*") if p.is_file())
    files = {p: hashlib.sha256((root / p).read_bytes()).hexdigest() for p in sorted(paths)}
    out = root / ".template" / "manifest.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"template_version": version, "source": "ankj/satellite-template", "files": files}, indent=2) + "\n")
    print(f"manifest: template v{version}, {len(files)} files")


if __name__ == "__main__":
    main()
