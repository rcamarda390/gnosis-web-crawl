---
title: "Private and team workspaces: Scheduled work and handoff"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Private and team workspaces: Scheduled work and handoff."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces.md
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces-4.md
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces-6.md
---

# Private and team workspaces

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Private and team workspaces: Scheduled work and handoff.

## Scheduled work and handoff

The sample policy above grants memory access only. To add a bot, provision a separate worker identity and grant the coordinator and worker their respective team permissions.

A scheduled job stores an instruction and an execution window. A bot or cloud worker calls claim from its existing scheduler. The memory server never executes instructions or contacts a model on its own. For private work, the principal owns the queue. For a shared project, give the coordinator schedule, steer, cancel and read. Give workers run. A worker with this grant can see a claimed job and its latest checkpoint but has no general memory access unless separately granted.

Use a stable eventId per intended job. Persist the exact request for retries, including runAt and expiresAt. Recomputing them on a retry causes a conflict. Dates are absolute Unix milliseconds. The example schedules a task now with one hour to finish. The server clock controls delivery and expiry.

```js
const now = Date.now()
const job = {
  op: "schedule", team: "atlas", project: "release", eventId: "calendar-42",
  content: "Check leap years at the century boundary",
  runAt: now, expiresAt: now + 3600000, requirements: ["year-1900"]
}
```

Send each operation to the workspace endpoint with the same project and team. Retain the job ID and keep lease receipts private. For example, a worker can ask for the next due job with the following request.

```json
{"op":"claim","team":"atlas","project":"release","leaseSeconds":60}
```

If job is null, wait for your next scheduled poll. Otherwise keep job.id and job.receipt in the worker and use check to re-read the instructions. A successful checkpoint returns the new step number. Pass it to ack along with the current revision. For calendar-42, include a passing check named year-1900 with evidence from an actual test.

## Scheduled work and handoff (cont. 1)

| Operation | Team permission | Fields and behavior |
| --- | --- | --- |
| schedule | schedule | Creates a job once per actor and event. Conflicting replays fail with 409. An identical replay returns its current state. |
| claim | run | Selects the oldest due job or returns a null job. leaseSeconds defaults to 60 and accepts 1 through 3600. The reply includes id, receipt, revision, step, leaseUntil, expiresAt and any previous checkpoint. |
| check | run | Send id and receipt immediately before an external effect. Read the current instructions, revision and checks again. Stop if ownership, authorization or the deadline changed. |
| renew | run | Send id, receipt, revision and leaseSeconds. Renewal cannot move the original deadline. |
| checkpoint | run | Send id, receipt, revision, current step, progress, next and checks. Each check has a unique name, boolean passed and nonempty evidence. The server increments the step. Save observed outcomes and artifact references. Exclude secrets, transcripts and private reasoning. |
| steer | steer | Send id, current revision, replacement content and optionally replacement requirements. Existing progress stays tagged with its old revision. The job keeps its original deadline. |
| ack | run | Send id, receipt, revision and step. Completion requires an active lease, the latest step, no failed checks and passing evidence for all required names under the current revision. Replay requires the original worker, receipt, revision and step, even after lease expiry. |
| cancel | cancel | Send id. The server invalidates the current receipt and stops redelivery. |
| status | read | Send id for state, attempt count, revision, step and dates. Responses omit job contents and receipts. |
