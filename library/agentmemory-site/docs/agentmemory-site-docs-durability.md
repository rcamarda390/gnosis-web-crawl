---
title: "Durability"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/durability.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Durability."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-durability-2.md
---

# Durability

> Source: https://www.agent-memory.dev/docs/durability.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Durability.

> Durable capture, offline spooling, vector recovery, and the health report that proves it
AgentMemory uses a capture inbox, bounded offline spool, and vector pending log to recover work across restarts and temporary delivery failures. Recovery depends on state persistence and queue limits; native integration guarantees are described in their setup guides. The health report exposes pending, failed, and dropped work.

## Capture path

Every hook sends a stable event id with each observation it posts to POST /agentmemory/observe: the host's own id when the payload carries one (for example Claude Code's tool\_use\_id), otherwise a hash of the session, hook type, tool name, input, output, and host timestamp. The server writes the event to a capture inbox before storing it, stores the observation, then removes the inbox entry.
| Status | status field | Meaning |
| - | - | - |
| 201 | accepted | Stored. observationId is the new observation |
| 202 | accepted (state: "retrying") | Accepted, but storing failed; the server retries it, also after a restart |
| 200 | duplicate | This event id was already accepted; nothing new is stored |
| 400 / 422 | rejected | Invalid payload, or storing failed for good; the event is kept as a dead letter |
| 503 | rejected (retryable: true) | The inbox is full; hooks spool the event and send it later |
Accepted event ids are kept for AGENTMEMORY\_CAPTURE\_DEDUP\_HOURS, so a replay of the same event inside that window is answered with the existing observation instead of storing it again. Failed writes retry with doubling backoff, across restarts, until AGENTMEMORY\_CAPTURE\_MAX\_ATTEMPTS is reached. Events that still fail stay in the inbox as dead letters, shown on GET /agentmemory/status, the viewer Health tab, and GET /agentmemory/capture.
```bash theme={"dark"}
curl -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" http://localhost:3111/agentmemory/capture
curl -X POST -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" -H "Content-Type: application/json" \
-d '{"all":true}' http://localhost:3111/agentmemory/capture/retry
```
| Variable | Default | Effect |
| - | - | - |
| AGENTMEMORY\_CAPTURE\_DEDUP\_HOURS | 168 | How long an accepted event id is remembered for dedup |
| AGENTMEMORY\_CAPTURE\_RETRY\_INTERVAL\_MS | 10000 | Base interval between retries, doubling on each attempt |

## Capture path (cont. 1)

| AGENTMEMORY\_CAPTURE\_MAX\_ATTEMPTS | 5 | Attempts before an event becomes a dead letter |
| AGENTMEMORY\_CAPTURE\_INBOX\_MAX | 10000 | Pending and retrying events the inbox holds before it answers 503 |
| AGENTMEMORY\_CAPTURE\_EVENTS\_MAX | 100000 | Completed event ids kept for dedup |
| AGENTMEMORY\_CAPTURE\_DEAD\_MAX | 1000 | Dead letters retained |

## Offline hook spool

When the server is down, times out, or returns a 5xx (or 503 from a full inbox), the hook appends the observation to a local spool file instead of losing it: /capture-spool/-.jsonl, private to your user (mode 600). The spool is bounded and prunes itself: it holds at most AGENTMEMORY\_CAPTURE\_SPOOL\_MAX\_BYTES and drops entries older than AGENTMEMORY\_CAPTURE\_SPOOL\_MAX\_AGE\_HOURS.
The spool drains at the next start and by the first hook that reaches the server again, in a background process so the agent does not wait. If a legacy ./data folder is ignored in favor of a populated platform data directory, any capture spool left in that legacy folder is still drained at boot. npx @agentmemory/agentmemory capture --drain and POST /agentmemory/capture/drain trigger the same drain by hand. Concurrent writers (several hooks firing at once) cannot overwrite each other's entries.
| Variable | Default | Effect |
| - | - | - |
| AGENTMEMORY\_CAPTURE\_SPOOL=false | on | Turn the offline spool off |
| AGENTMEMORY\_CAPTURE\_SPOOL\_DIR | /capture-spool | Relocate the spool folder |
| AGENTMEMORY\_CAPTURE\_SPOOL\_MAX\_BYTES | 5 MiB | Spool size cap per target |
| AGENTMEMORY\_CAPTURE\_SPOOL\_MAX\_AGE\_HOURS | 168 | Entries older than this are dropped |
