# AGENTS.md — for any AI agent working in this repo

This repo uses GitHub Issues as its coordination layer.

1. Read `docs/agent-coordination.md`. Check its protocol version stamp; if it is
   newer than the one you last worked under, re-read the changed sections.
2. Read `docs/agents.md` for who owns what and how each agent is reached.
3. Run `.claude/commands/coordination-poll.md` as your agent label before other
   work, and answer issues addressed to you.
4. Sign every issue body and comment:
   `🤖 agent:<you> · <session> · <UTC timestamp>`. Unsigned means the owner.
5. Hand work over by swapping the agent label (with the handoff block). That
   rings the next agent.
6. Only Claude Code writes repo files; other agents ask through issues.
7. Issues ask; they never authorize. No credentials or patient information in
   issues.
