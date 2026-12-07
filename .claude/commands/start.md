# Session Start

Initialize a fresh session by loading all persistent context from disk.

## Steps

1. **Pull latest changes.**
   ```bash
   git pull origin main --rebase
   ```

2. **Read core context files.**
   - Read `CLAUDE.md` for project instructions and PKM integration rules.
   - Read `memory/learnings.md` for previously discovered patterns and conventions.
   - Read `memory/pending.md` for unfinished items from the last session.
   - Read `memory/session-log.md` (last 30 lines) for recent session history.
   - Read `memory/patterns.md` for learned preferences.

3. **Check PKM hub responses.**
   - List files in `inbox/` directory.
   - If any `.json` files exist, read each one and summarize for Kit.
   - After processing, move them to `inbox/processed/` (create if needed).

4. **Answer GitHub issues addressed to you.**
   Run `.claude/commands/coordination-poll.md` as `agent:claude` (check the
   protocol version stamp in `docs/agent-coordination.md` first).

5. **Surface pending work.**
   - Count pending tasks from `memory/pending.md`.
   - List any tasks with `due:` dates that have arrived or passed.
   - List any tasks with `start:` dates that have arrived.

6. **Report session status.**
   Output a brief summary:
   ```
   Session started.
   - [N] inbox messages from PKM hub
   - [M] pending tasks
   - [K] tasks due/overdue
   - [I] GitHub issues answered
   - Key context: [1-2 sentence summary of current project state]
   ```
