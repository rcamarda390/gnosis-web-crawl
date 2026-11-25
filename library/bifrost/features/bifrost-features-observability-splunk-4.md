---
title: "Splunk: Indexer acknowledgement"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/splunk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Splunk: Indexer acknowledgement."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-splunk.md
  - by-subject/bifrost/features/bifrost-features-observability-splunk-3.md
  - by-subject/bifrost/features/bifrost-features-observability-splunk-5.md
---

# Splunk

> Source: https://docs.getbifrost.ai/features/observability/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Splunk: Indexer acknowledgement.

## Indexer acknowledgement

By default the connector delivers over HEC fire-and-forget: once Splunk returns 200, the batch is considered sent. If your HEC token has indexer acknowledgement enabled, Splunk requires every request to carry a channel and confirms data only once it is indexed to disk. Set indexer_ack: true to turn this on.

With acknowledgement enabled, the connector:

* Sends a per-instance channel (X-Splunk-Request-Channel) on every request.
* Tracks each batch's ackId and polls POST <endpoint>/services/collector/ack (every ack_poll_interval_ms) until Splunk confirms the batch was indexed.
* Resends a batch that is not acknowledged within ack_timeout_ms, up to max_ack_attempts times, then drops it.

```json theme={null}
{
  "name": "splunk",
  "config": {
    "endpoint": "https://localhost:8088",
    "token": "env.SPLUNK_HEC_TOKEN",
    "events_index": "bifrost_llm",
    "metrics_index": "bifrost_metrics",
    "indexer_ack": true,
    "ack_timeout_ms": 30000,
    "max_ack_attempts": 3
  }
}
```

> [!WARNING]
>
> Enable indexer_ack only when the HEC token actually has indexer acknowledgement turned on. An ack-enabled token rejects requests that lack a channel, so leaving this off against such a token drops all delivery; conversely, a non-ack token returns no ackId, so turning it on adds overhead with nothing to confirm.

> [!NOTE]
>
> Acknowledgement trades a little overhead (per-channel poll traffic, plus unacknowledged batches held in memory until confirmed) for delivery confirmation. Delivery stays at-least-once: only unacknowledged batches are resent, so duplicates are rare but possible if an acknowledgement is lost after indexing. Leave acknowledgement off unless your token requires it or you need indexing confirmation.

## Attribution fields

Bifrost attributes each request to a virtual key, user, team, customer, business unit, and project. Because a request can be attributed to a *set* (multi-tenant), the connector shapes attribution differently for events and metrics:

* Events carry one multi-value field per dimension (team_ids, team_names, customer_ids, customer_names, business_unit_ids, business_unit_names) as native JSON arrays, so customer_ids=acme matches a member of the set. Virtual-key, user, project and stored-prompt attribution stay scalar (virtual_key_id, virtual_key_name, user_id, user_name, project_id, project_name, prompt_id, prompt_name, prompt_version), since a request is scoped to at most one project and runs at most one prompt.
* Metrics dimensions must be scalar (a comma-joined value would break mstats ... BY), so metric dimensions keep the singular form (customer_id, team_id, ...). Multi-tenant metric attribution reflects the primary tenant only.

> [!NOTE]
>
> The event field names (*_ids / *_names) are Splunk-specific and differ from the singular tags used by other connectors. Build your SPL against the plural, multi-value field names.
