---
title: "Async Jobs: In Relay Logs"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/async-jobs.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Async Jobs: In Relay Logs."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-async-jobs.md
  - by-subject/bifrost/relays/bifrost-relays-async-jobs-3.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/relays/async-jobs.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Async Jobs: In Relay Logs.

## In Relay Logs

The start call is a row like any other, with its job id and the status started. When the job ends, a job row is added with the final status, the units and the charge. It links to the start call's row and carries that call's model, route and the names of its virtual key, user, team and project, read from the start call's row as an LLM job's row is. Start rows are written in batches, so a job a caller's status check settles within a few seconds of starting waits for that row and is settled on the next check; past a minute it settles without it. Only the start call's x-bf-dim-* values are stored with the job, so its charge keeps its [custom labels](by-subject/bifrost/features/bifrost-features-observability-prometheus.md) in metrics. A job Bifrost could not price still gets its row, with the reason and a blank cost, and nothing is charged. A job whose relay was deleted before it finished is still checked until its timeout, since a relay can be missing for a moment during a reload, and then ends as *relay deleted or could not be loaded*.

If a start call's reply names no job id Bifrost can use (an empty reply, a body that is not JSON, a missing or blank id, or one Bifrost will not follow), the call is charged its fee as usual and its row is marked Job not tracked, with the reason.

The job row also shows how the job was followed: how many status checks Bifrost sent (a sweep that skips the job because another node is settling it sends nothing, so it does not count), the last job status it read, the HTTP status of the check that ended it, and when it was settled. The replies to those checks are not stored.

## In Relay Logs (cont. 1)

A caller's own status check can also end the wait: when its reply shows the job finished, and Bifrost read that reply whole rather than streaming it back (an event stream, a route that forces streaming, or a reply past the large-response threshold is streamed, and its job is settled by Bifrost's own polling at the same price), Bifrost polls the job itself at once, with the job's stored status check, and charges it from that reply, never from the caller's, so a trimmed or shaped reply cannot change the charge. The job row names the check that triggered it. If Bifrost's poll fails or still sees the job running, the caller's check settles nothing and Bifrost's own polling decides. A job its upstream reports finished is settled this way even past its timeout. Bifrost's own polling stays the backstop, and a job is still charged once whichever check finds it finished first.

> [!NOTE]
>
> Jobs are recorded by request logging. With logging off, the start call is still charged its fee, but no job is followed or charged.

## Job ids Bifrost will not follow

The job id comes from the API's reply and goes into the status check's path. To keep it from reaching another path on the API with the relay's credential, Bifrost only follows an id of printable characters with no spaces, \, ?, #, . or .. path segments (also with ;params after them, as in ..;x). There is no length limit. A reply with any other id is charged as an ordinary call and the job is not followed.
