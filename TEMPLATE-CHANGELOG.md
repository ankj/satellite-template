# Template changelog

Repos created from this template copy its files once; GitHub never updates
them. Three things keep them current:

1. **Self-check:** every Claude session in a repo runs
   `scripts/template-sync.py --check` first (coordination poll, step 0) and
   applies updates with `--apply`.
2. **Weekly alarm:** `.github/workflows/template-drift.yml` opens one
   `agent:claude` issue in any repo that falls behind.
3. **Hub audit:** pkm's weekly review lists repos behind the template, and
   checks the template against pkm, which stays canonical.

`.template/manifest.json` lists the template-owned files with their hashes, so
sync replaces only files a repo hasn't changed. Per-project files (README.md,
CLAUDE.md, memory/, inbox/, outbox/, vault/) are never touched. To release:
bump the version below, run `python3 scripts/template-manifest.py`, commit.

TEMPLATE_VERSION: 4 · agent coordination protocol 1.4

- **4 · 2026-12-09** · `.template/exclude`: a repo can opt out of template files
  it doesn't need (e.g. hub-messaging commands in a non-satellite repo).
- **3 · 2026-12-07** · Drift system: `.template/manifest.json`,
  `scripts/template-sync.py` (check/apply, never overwrites local changes),
  `scripts/template-manifest.py` (release tool), weekly `template-drift`
  workflow, and a drift check as step 0 of the coordination poll.
- **2 · 2026-12-07** · Agent coordination layer built in: protocol doc with
  version stamp, agent registry, adversarial review, labels manifest and sync
  workflow, issue templates, coordination poll, handoff doorbell workflow,
  doorbell lock script and per-repo doorbell routine setup, `AGENTS.md`.
  Removed personal contact details from `CLAUDE.md`.
- **1 · 2026-04-02** · Initial satellite template (outbox/inbox JSON to the hub,
  memory files, optional Obsidian vault).
