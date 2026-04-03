# [Project Name] — PKM Satellite

A satellite project repo for Kit's PKM system. Created from [ankj/satellite-template](https://github.com/ankj/satellite-template).

## Quick Setup

1. **Create from template:** Click "Use this template" on GitHub
2. **Edit CLAUDE.md:** Fill in project name, description, scope, and success criteria
3. **Add repo secret:** Settings → Secrets → `PKM_PAT` = your fine-grained GitHub PAT
   - Token scope: `ankj/pkm` repo, permission: `contents: write`
4. **Start a session:** Run `/start` in Claude Code to initialize

## How It Works

This repo communicates with [ankj/pkm](https://github.com/ankj/pkm) (the hub) via structured JSON messages:

- **Send to PKM:** `/send-to-pkm` writes to `outbox/` → triggers `notify-pkm.yml` → PKM processes
- **Receive from PKM:** Check `inbox/` at session start for hub responses
- **Session flow:** `/start` → work → `/wrap-up` (persists learnings to `memory/`)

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
