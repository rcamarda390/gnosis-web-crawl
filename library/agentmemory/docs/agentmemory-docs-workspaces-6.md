---
title: "Private and team workspaces: Scheduled work and handoff (cont. 2)"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Private and team workspaces: Scheduled work and handoff (cont. 2)."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces.md
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces-5.md
---

# Private and team workspaces

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Private and team workspaces: Scheduled work and handoff (cont. 2).

## Scheduled work and handoff (cont. 2)

A lost worker's lease eventually expires. The next worker receives a fresh receipt and the previous checkpoint. A stale revision or step returns 409. Re-read with check before retrying. Never acknowledge a check that has not run. A worker supplies its own evidence, so use independent validation for consequential actions.

Workers may receive a job more than once during its execution window. Use the job ID as the downstream idempotency key. A check and an external action cannot form one transaction. Cancellation cannot undo an effect already sent. Completion and cancellation discard the instruction and checkpoint contents and retain the final step number. Expiration prevents delivery and does not erase stored data. This queue scans the project's job records on claim and fits modest local deployments.

A successful response means the state worker accepted the transition. The [default file store](by-subject/agentmemory/docs/agentmemory-docs-reliability-state-storage.md) normally flushes every two seconds. A crash before the next flush can lose a new job, roll back a checkpoint or make a cancelled or completed job eligible for delivery again. Keep an independent record of consequential actions and reconcile it after a crash before resuming workers. Audit logging is best effort.

Run node --import tsx eval/runner/workspace-jobs.ts after building for a full handoff with simultaneous claims, a failed check, revised acceptance criteria, restart, redelivery and cancellation.

Run npm run build and node --import tsx eval/runner/workspace.ts to exercise the built service in a disposable home.
