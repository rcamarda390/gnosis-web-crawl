---
title: "Async Jobs: What is charged"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/async-jobs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Async Jobs: What is charged."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-async-jobs.md
  - by-subject/bifrost/relays/bifrost-relays-async-jobs-2.md
  - by-subject/bifrost/relays/bifrost-relays-async-jobs-4.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/relays/async-jobs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Async Jobs: What is charged.

## What is charged

| The job | Charged |
| - | - |
| Started | The start route's fee, like any call. |
| Reports a succeeded status | Its final reply priced with the job's usage, once. |
| Reports a failed status | Nothing more. |
| Succeeds, but its reply lacks what usage reads (units, cost_path, or tokens when the job reads neither) | Nothing more. Check the paths in usage. Token paths inherited from the relay do not count against a job priced by units or a cost path. |
| Still running at its last check, after timeout_seconds | Nothing more. |
| A check fails: unknown to the API (404), the credential is refused (401, 403), another 4xx, throttling or 5xx | Nothing yet. Bifrost tries again until timeout_seconds, since these are often temporary (a job not visible yet, a key being rotated). If the last check still fails, nothing more. |

A caller that retries a start and gets the same job id back (Textract does this for a repeated ClientRequestToken) pays the start fee again, but the job is charged only once, also when the retry comes after the job finished. Set reused_id_is_new_job only for an API that reuses ids for new work.

> [!NOTE]
>
> If a gateway node charges a budget and then cannot save that it did, another node can count that one job against the budget a second time. The job's row in the Relay Logs is still written once.

The final charge goes to the budgets of the virtual key, team and customer that started the job, even if they changed since. It counts no extra request against rate limits.

## Status checks are free

A caller's own status check is never charged, and needs no route of its own. Bifrost compares each call with the job's status check: the method, the path, the query fields, the fixed headers and the fixed body fields, with any job id in place of {{job.id}}. A call that matches, and names a job Bifrost started with that status check (still running or already settled, so a caller can keep reading a finished job's results), is relayed free on any route. A made-up id is not a status check, so that call follows the relay's routes and is priced by them. A disabled route still answers 404, and a job id Bifrost will not follow (see below) does not count either.

Fields the status check does not mention can be anything, so a caller may add its own paging token. A number in a paging field (MaxResults, limit, page_size, offset and similar names) may be any number, so MaxResults: 1 in the status check still matches a caller asking for 1000. Every other number must match exactly, as text does, so a numeric operation code such as "Action": 1 cannot be swapped for another. A list must have the same number of items, so a batch call cannot carry an extra operation.

Field-by-field matching applies to JSON and form bodies. An XML or plain-text body is a status check only when it is exactly the status check's body and that body does not contain {{job.id}}; otherwise the call follows the relay's routes and is priced by them.

## Editing a route while jobs run

Jobs are filed under their status check, not under the route that started them:

* Editing the start route (its path, headers, price or forced fields) leaves running jobs alone. Callers' status checks for them stay free, and a start retried after the edit is still the same job, charged once.
* Editing the status check itself makes it a different call. Jobs started before the edit still settle, but callers' checks for them follow the routes, and a start retried after the edit counts as a new job.
* Deleting the route leaves its running jobs to settle on their own; callers' checks for them follow the routes.
* Routes that share one status check share their jobs: a start that returns an id another route's open job already has is that job, charged once at its price.
