# Send to PKM

Send a message to the PKM hub (ankj/pkm). This writes a structured JSON message to `outbox/`,
commits, and pushes — which triggers the hub's `satellite-inbox.yml` workflow to process it.

## Steps

1. **Determine message content from user input.**
   Ask the user (or infer from context) the following:
   - **Type**: `task` (create a task in PKM), `info` (context update), `question` (needs Kit's input), or `result` (report completed work)
   - **Text**: Description of the message
   - **Target project**: Which PKM project file this relates to (e.g., `finance.md`, `church.md`, `inbox.md`)
   - **Priority**: `normal` (default), `high`, or `urgent`
   - **Context**: `@shallow`, `@deep`, etc. (for tasks only)
   - **Due date**: If applicable (for tasks only)
   - **Needs reply**: Whether the hub should respond (for questions)
   - **Success criteria**: What "done" looks like (optional)

2. **Determine current status.**
   - `completed` — Work is done, reporting results
   - `blocked` — Cannot proceed, need input from Kit or PKM
   - `needs_review` — Work done but needs Kit to review/approve

3. **Build the JSON message.**
   Read the repo name from the git remote to populate the `from` field.
   ```bash
   REPO_NAME=$(basename -s .git $(git remote get-url origin) 2>/dev/null || echo "unknown")
   ```

   Write the following to `outbox/{timestamp}.json`:
   ```json
   {
     "from": "{repo-name}",
     "timestamp": "{ISO-8601 now}",
     "status": "{completed|blocked|needs_review}",
     "iteration": 1,
     "messages": [
       {
         "type": "{task|info|question|result}",
         "text": "{description}",
         "project": "{target-file.md}",
         "context": "{@context}",
         "due": "{YYYY-MM-DD}",
         "priority": "{normal|high|urgent}",
         "needs_reply": false,
         "success_criteria": "{optional}"
       }
     ]
   }
   ```

   Omit fields that are not applicable (don't include empty strings).

4. **Commit and push.**
   ```bash
   git add outbox/
   git commit -m "Send to PKM: {one-line summary}"
   git push origin main
   ```

5. **Confirm to user.**
   Report: "Sent to PKM hub: {type} — {one-line summary} (priority: {priority})"
