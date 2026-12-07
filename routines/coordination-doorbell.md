# Routine: Coordination doorbell (one per repo)

Wakes Claude, or rings another agent's bell, within about a minute of a
hand-off on this repo (protocol 1.4, `docs/agent-coordination.md` → Doorbell).
Without it, hand-offs wait for the next scheduled run.

## Setup (owner, about two minutes, once per repo)

1. claude.ai/code/routines → **New**. Name: `Coordination doorbell – <repo>`.
2. Repository: this repo. Model: Sonnet. Connectors: Gmail (for bells) and the
   GitHub or Composio connector.
3. Trigger: **GitHub event → Issue → labeled** on this repo. (The form allows
   one GitHub trigger; new issues fire it too, one event per label.)
4. Prompt: paste the block below, replacing `<repo>` and filling in the bells
   from the hub's private `docs/agents.md`.
5. Test: open an issue labelled `agent:claude` + `type:question` asking for the
   time. One signed reply should appear within a few minutes.

## Prompt

```text
You are the coordination doorbell for ankj/<repo>, running as agent:claude.
A GitHub issue event started this run. An issue created with several labels
fires one event per label, so several runs can start at once; a lock makes sure
only one acts.

1. Read the triggering issue. If it is closed, stop. Find its one `agent:*`
   label; if none, stop.
2. Lock: from the repo checkout run
     bash scripts/doorbell-lock.sh <issue number>-<agent name> <comment count>
   Exit 0: continue. Any other exit: stop with no changes.
3. agent:claude → read .claude/commands/coordination-poll.md and run it as
   agent:claude, triggering issue first, within its caps. Sign as
   "🤖 agent:claude · doorbell · <UTC ISO time>" using `date -u`.
4. Another agent → send its bell with Gmail (body: the issue link and the title
   only), then stop with no comments, labels or edits. Skip the bell if that
   agent wrote the newest message. No Gmail tool → send nothing, say so.
   Bells:
   · agent:<name> → to <address>, subject "<subject format its listener expects>"
   · any other agent → no bell; say "no bell configured for <agent>".

If you change repo files, commit "Coordination doorbell – YYYY-MM-DD HH:MM" and
push with fetch/rebase/retry (max 4, never force).
```

## How the pieces fit

- `.github/workflows/handoff-doorbell.yml`: a `HANDOFF` comment re-applies the
  issue's agent label, so comment hand-offs ring too.
- `scripts/doorbell-lock.sh`: a git lock on the branch `claude/doorbell-locks`,
  keyed by repo, issue, agent and comment count, so one run acts per turn.
- A reconciling run (the hub's, or a scheduled one here) sweeps anything missed.
