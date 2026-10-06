---
title: "Splunk: Searching your data"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/splunk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Splunk: Searching your data."
relates_to: ["bifrost-features-observability-splunk", "bifrost-features-observability-splunk-3", "bifrost-features-observability-splunk-5"]
---

# Splunk

> Source: https://docs.getbifrost.ai/features/observability/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Splunk: Searching your data.

## Searching your data

Events and metrics live in different index types, so they are queried differently.

**Events**: a normal search against the event index:

```
index=bifrost_llm sourcetype="bifrost:llm" status=error
```

Each event exposes flat, top-level fields: `request_id`, `trace_id`, `provider`, `model`, `status`, `input_tokens`, `output_tokens`, `total_tokens`, `cost`, `latency_ms`, and attribution fields.

**Metrics**: use `mstats` (note the leading pipe and the `metric_name` filter, both required):

```
| mstats avg(_value) WHERE index=bifrost_metrics AND metric_name=* BY metric_name
```

To break a single metric down by dimension:

```
| mstats avg(_value) WHERE index=bifrost_metrics AND metric_name="bifrost.requests.total" BY provider, model
```

***

## TLS

HEC is served over HTTPS. The connector verifies the server certificate against the system CA pool by default. For an on-prem HEC that uses a self-signed or private-CA certificate, you have two options:

* **`ca_cert`** (recommended): supply the PEM-encoded CA certificate so the self-signed/private-CA endpoint is *trusted* while verification stays on:

  ```json theme={null}
  {
    "ca_cert": "env.SPLUNK_CA_CERT"
  }
  ```

* **`insecure_skip_verify`** (development / isolated environments only): disable verification entirely. This encrypts the connection but does not authenticate it, leaving it open to man-in-the-middle attacks. Not for production, use `ca_cert` instead.

  ```json theme={null}
  {
    "insecure_skip_verify": true
  }
  ```

<Warning>
  `insecure_skip_verify` takes precedence over `ca_cert`: when it is enabled, verification is off and `ca_cert` is ignored. Prefer `ca_cert` in production, and always reference it via an environment variable (`env.SPLUNK_CA_CERT`) rather than embedding PEM text directly in `config.json` or the database.
</Warning>

***

## Indexer acknowledgement

By default the connector delivers over HEC fire-and-forget: once Splunk returns `200`, the batch is considered sent. If your HEC token has **indexer acknowledgement** enabled, Splunk requires every request to carry a channel and confirms data only once it is indexed to disk. Set `indexer_ack: true` to turn this on.

With acknowledgement enabled, the connector:

* Sends a per-instance channel (`X-Splunk-Request-Channel`) on every request.
* Tracks each batch's `ackId` and polls `POST <endpoint>/services/collector/ack` (every `ack_poll_interval_ms`) until Splunk confirms the batch was indexed.
* Resends a batch that is not acknowledged within `ack_timeout_ms`, up to `max_ack_attempts` times, then drops it.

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

<Warning>
  Enable `indexer_ack` only when the HEC token actually has indexer acknowledgement turned on. An ack-enabled token **rejects** requests that lack a channel, so leaving this off against such a token drops all delivery; conversely, a non-ack token returns no `ackId`, so turning it on adds overhead with nothing to confirm.
</Warning>

<Note>
  Acknowledgement trades a little overhead (per-channel poll traffic, plus unacknowledged batches held in memory until confirmed) for delivery confirmation. Delivery stays **at-least-once**: only unacknowledged batches are resent, so duplicates are rare but possible if an acknowledgement is lost after indexing. Leave acknowledgement off unless your token requires it or you need indexing confirmation.
</Note>

***
