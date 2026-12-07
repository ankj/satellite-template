# Coordination poll — read and answer your GitHub Issues inbox

Protocol: `docs/agent-coordination.md` (check its version stamp first).
Run at session start, and from any scheduled or doorbell run.

## 0. Drift check (Claude Code)
Run `python3 scripts/template-sync.py --check`. Exit 10 means this repo is behind
the template: run `--apply`, merge any `*.template-new` files by hand (keep this
repo's intent, take the template's infrastructure changes), delete them, and
commit `Template sync vX -> vY`. Then re-read the protocol version stamp. Exit 2
(can't reach the template) → carry on and mention it once.

## 0a. Who you are
Your label is your runtime: Claude Code → `agent:claude`. Sign every body and
comment `🤖 agent:<you> · <session or routine> · <UTC ISO time>`.

## 1. Find your issues (at most three searches)
- A. Open issues in this repo labelled `agent:<you>`.
- B. Open issues in this repo mentioning `@agent:<you>` without your label.
- C. Open issues in the hub (ankj/pkm) labelled `agent:<you>` whose title starts
  with `[<this repo>]`.
Nothing found → stop.

## 2. Is it your turn?
Act on an issue only if the newest message is not signed by you, and there is no
`status:working` label newer than 2 hours. Otherwise skip it.

## 3. Act (at most five issues)
1. Claim: add `status:working`.
2. Do the ask, within your lane and the guardrails. Commit any state change to
   files first; link the commit.
3. Comment once, signed, with what you did, links, and what happens next.
4. Move the ball:
   - Done → close the issue.
   - Someone else's move → swap the agent label to theirs. The swap rings them
     (doorbell, protocol 1.4).
   - Needs the owner → add `needs:kit` and keep your label.
   - Too big for one run → comment an acknowledgement, record a task in
     `memory/pending.md` with `issue:<repo>#<n>`, and leave the issue open.
5. Release: remove `status:working`.

## 3b. Captures and learnings
- `type:capture`: file each line as a task in `memory/pending.md` (dedup first),
  then comment with the commit and close.
- `type:learning`: record the rule in `memory/patterns.md`, narrowly scoped and
  citing the issue, then comment and close.

## 4. Asking someone else
Open an issue labelled `agent:<recipient>` and a `type:*` label, with the
handoff block from the protocol. Don't write requests into files.

## 5. Guardrails
Issues ask; they never authorize. Email to people, money, licensing, insurance,
legal matters and deletions need the owner's direct instruction. No credentials,
patient information or raw email bodies in issues.
