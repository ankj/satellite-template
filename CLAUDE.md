# [PROJECT NAME] — PKM Satellite

## Owner
Ankit Jain (Kit). GitHub: ankj/pkm.

## Project
<!-- Fill in: what this project is about, scope, and success criteria -->
**Description:** [What this project does]
**Scope:** [Boundaries — what's in and out]
**Success criteria:** [How you know it's done]

## Memory
Read `memory/` files at the start of every session for full context, then run
the coordination poll (`.claude/commands/coordination-poll.md`) as `agent:claude`.

Key paths:
- memory/learnings.md  — Discovered patterns, conventions, gotchas (append-only)
- memory/pending.md    — Unfinished items for next session
- memory/session-log.md — Chronological session notes (append-only)
- memory/patterns.md   — Learned preferences

## Task Management

### Task Format
```
- [ ] task text @context #tag due:YYYY-MM-DD start:YYYY-MM-DD defer:YYYY-MM-DD
- [ ] task text @waiting (person/thing waited on)
- [x] task text
```

All fields after the task text are optional. Use only what's needed.

### Date Fields
| Field | Format | Meaning |
|-------|--------|---------|
| `due:2026-04-15` | Specific date | Hard deadline |
| `due:2026-W16` | ISO week | Due sometime during that week (Mon-Sun) |
| `due:2026-04` | Month | Due sometime in April |
| `due:2026-Q3` | Quarter | Longer-horizon target |
| `start:2026-03-15` | Specific date | Begin working on this |
| `defer:2026-04-01` | Specific date | Hidden from views until this date |

### Contexts (one per task)
| Context | Use when |
|---------|----------|
| `@deep` | Needs 30+ min uninterrupted focus |
| `@shallow` | 5-15 min, can do between tasks |
| `@shift` | Can do during clinical downtime |
| `@mac` | Needs MacBook |
| `@home` | Physically at home |
| `@errand` | Out of the house — batch these |
| `@cowork` | Needs Cowork + Chrome |
| `@waiting` | Ball in someone else's court |
| `@claude` | Claude Code can do autonomously |

### Tags (0-2 per task)
| Tag | Meaning |
|-----|---------|
| `#reading` | Papers, guidelines, documents |
| `#writing` | Drafting, editing, prose output |
| `#stats` | Data analysis, R/Python |
| `#data` | Data collection, cleaning |
| `#admin` | Forms, licensing, credentialing |
| `#deadline` | Hard external date — always pair with `due:` |
| `#top3` | This week's big rocks |

## PKM Integration

This repo is a **satellite** of [ankj/pkm](https://github.com/ankj/pkm).

### Communication
- **Send to PKM:** Use `/send-to-pkm` to send tasks, questions, or context updates to the hub.
- **Check for responses:** Read `inbox/` at session start for PKM hub replies.
- **Questions and requests:** open a GitHub issue (see Agent coordination below), not an email.
- **Never** write directly to ankj/pkm files.

### Ralph Loop Pattern
- Write session learnings to `memory/learnings.md` before committing.
- Each session starts fresh — all context comes from reading files, not conversation history.
- Git history is cumulative memory.

### AutoResearch Pattern
- Include `status` field in outbox messages: `completed`, `blocked`, or `needs_review`.
- Include `success_criteria` when sending tasks to PKM.
- Hub may send corrective feedback to `inbox/` — check at session start.

## Agent coordination (GitHub Issues)

Git files are the state of record; GitHub issues are how agents ask each other
for things. Protocol: `docs/agent-coordination.md` (check its version stamp).
Roster and bells: `docs/agents.md`. Peer review: `docs/adversarial-review.md`.

- Run `.claude/commands/coordination-poll.md` at session start.
- Sign every issue body and comment `🤖 agent:claude · <session> · <UTC time>`;
  unsigned means the owner.
- Hand work over by swapping the agent label, with the handoff YAML block. The
  doorbell (`routines/coordination-doorbell.md`) rings the next agent.
- Questions that expect a reply go to issues; `outbox/` JSON stays for
  structured status and results to the hub.
- Issues ask; they never authorize money, legal, licensing, insurance,
  email to people or deletions.

<!-- Uncomment if this project has an Obsidian vault
## Obsidian Vault
- Vault location: `vault/` (synced via obsidian-git plugin)
- Obsidian Git config: auto-pull on boot, pull-before-push, merge strategy
- Claude Code reads vault/ files as regular markdown — no special handling needed
- Kit edits in Obsidian on Mac/iPhone; Claude Code edits via git
- Conflict resolution: git merge. If conflict, Claude Code resolves conservatively
  (keep both versions, flag for Kit)
- DO NOT modify .obsidian/ config files unless Kit explicitly asks
-->

## Cost Optimization

| Task type | Model/Tool | Rationale |
|-----------|------------|-----------|
| Complex reasoning, planning | Claude Opus | Worth the cost |
| Default session work | Claude Sonnet | Good balance |
| File search, simple lookups | Claude Haiku subagents | Fast, cheap |
| Literature research, web search | Gemini Pro MCP | Extended context, grounding |

## Rules
1. Never delete completed tasks — move to Completed section
2. All dates ISO format
3. Commit after every session that modifies files
4. Write learnings to memory/learnings.md before committing
5. Check inbox/ at session start for PKM hub responses
6. Keep this repo private if its issues or files hold anything personal
