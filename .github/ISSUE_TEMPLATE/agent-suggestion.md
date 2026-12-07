---
name: Agent suggestion
about: Structured handoff — see docs/agent-coordination.md
title: ""
labels: ["type:suggestion"]
---

🤖 agent:<sender> · <routine or session> · <UTC ISO-8601 timestamp>
<!-- Kit: delete the line above when writing yourself — unsigned means you. -->

```yaml
from: agent:<sender>
to: agent:<recipient>
type: suggestion
priority: normal
inputs: []
acceptance: <what done looks like>
record-of: none
key: <idempotency key>
```

## Ask
<One concrete ask.>
