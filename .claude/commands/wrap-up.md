# Session Wrap-Up

Persist session context and prepare for the next session.

## Steps

1. **Capture session learnings.**
   Append to `memory/learnings.md` any new patterns, conventions, or gotchas
   discovered during this session. Format:
   ```
   ### YYYY-MM-DD
   - [learning 1]
   - [learning 2]
   ```

2. **Update pending items.**
   Review work done this session. For anything unfinished:
   - Add to `memory/pending.md` with enough context to resume cold.
   - Remove items from `memory/pending.md` that were completed this session.

3. **Update session log.**
   Append to `memory/session-log.md`:
   ```
   ### YYYY-MM-DD
   - [summary of what was done]
   - [decisions made]
   - [items sent to PKM hub, if any]
   ```

4. **Suggest PKM updates.**
   Review the session for items that should go to the PKM hub:
   - Completed tasks that PKM should know about
   - New tasks discovered that belong in a PKM project file
   - Questions for Kit that need a response
   - Context updates (new information learned)

   If any exist, ask Kit: "Want me to send these to PKM via /send-to-pkm?"

5. **Commit and push.**
   ```bash
   git add -A
   git commit -m "Session wrap-up – YYYY-MM-DD"
   git push origin main
   ```
