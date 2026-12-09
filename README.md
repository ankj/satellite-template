# [Project Name] — PKM Satellite

A satellite project repo for Kit's PKM system. Created from [ankj/satellite-template](https://github.com/ankj/satellite-template).

## Quick Setup

1. **Create from template:** Click "Use this template" on GitHub
2. **Edit CLAUDE.md:** Fill in project name, description, scope, and success criteria
3. **Add repo secret:** Settings → Secrets → `PKM_PAT` = your fine-grained GitHub PAT
   - Token scope: `ankj/pkm` repo, permission: `contents: write`
4. **Labels:** run the "Labels sync" workflow once (Actions tab) to create the
   `agent:*`, `type:*` and `needs:kit` labels.
5. **Doorbell (recommended):** set up the per-repo doorbell routine in
   `routines/coordination-doorbell.md` so hand-offs ring agents within a minute.
6. **Start a session:** Run `/start` in Claude Code to initialize

New repos should be **private** if their issues or files will hold anything
personal. This template is public, so it carries no personal details.

## How It Works

This repo communicates with [ankj/pkm](https://github.com/ankj/pkm) (the hub) via structured JSON messages:

- **Send to PKM:** `/send-to-pkm` writes to `outbox/` → triggers `notify-pkm.yml` → PKM processes
- **Receive from PKM:** Check `inbox/` at session start for hub responses
- **Session flow:** `/start` → work → `/wrap-up` (persists learnings to `memory/`)

## Agent coordination

Every repo made from this template inherits the agent coordination layer from
the hub (protocol 1.4):

| File | Purpose |
|---|---|
| `docs/agent-coordination.md` | The protocol: labels, signatures, turn rule, handoff block, claim lease, doorbell, guardrails, with a version stamp |
| `docs/agents.md` | Who works this repo and each agent's bell |
| `docs/adversarial-review.md` | Agents check each other's high-stakes work |
| `.claude/commands/coordination-poll.md` | The procedure an agent runs to answer its issues |
| `AGENTS.md` | Entry point for any AI agent in the repo |
| `.github/labels.json` + `workflows/labels-sync.yml` | The label set, applied in one run |
| `.github/ISSUE_TEMPLATE/` | Request, question, decision and suggestion templates |
| `.github/workflows/handoff-doorbell.yml` + `scripts/doorbell-lock.sh` | Comment hand-offs ring; one doorbell run acts per turn |
| `routines/coordination-doorbell.md` | Per-repo doorbell routine setup |
| `TEMPLATE-CHANGELOG.md` + `.template/manifest.json` | Template version and owned files |
| `scripts/template-sync.py` + `workflows/template-drift.yml` | Keep this repo in step with the template (see below) |

## Staying current with the template

GitHub copies a template once; later template changes never arrive on their
own. This repo checks itself:

- Every Claude session runs `python3 scripts/template-sync.py --check` first and
  applies updates (`--apply`). Files you changed here are never overwritten; the
  template's version lands beside them as `*.template-new` to merge.
- A weekly workflow opens a "Template drift" issue for Claude if the repo falls
  behind.
- To opt out of template files this repo doesn't need, list them in
  `.template/exclude` (one path or wildcard per line).

## Optional: Obsidian Vault

To add an Obsidian vault to this project:

1. Open the `vault/` directory as an Obsidian vault
2. Enable Community Plugins → install `obsidian-git`
3. Configure obsidian-git:
   - Auto-pull on boot: **true**
   - Pull before push: **true**
   - Sync method: **merge**
4. Uncomment the `## Obsidian Vault` section in CLAUDE.md

## Architecture

```
This repo (satellite)          ankj/pkm (hub)
┌──────────────────┐          ┌──────────────────┐
│ outbox/*.json    │ ──push──→│ satellite-inbox   │
│ inbox/*.json     │ ←─API───│ agent-inbox/      │
│ memory/          │          │ project files     │
│ vault/ (optional)│          │                   │
└──────────────────┘          └──────────────────┘
```
