---
title: "Audit Log Connectors: Secrets"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-log-connectors/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Audit Log Connectors: Secrets."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview-4.md
---

# Audit Log Connectors

> Source: https://docs.getbifrost.ai/enterprise/audit-log-connectors/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Audit Log Connectors: Secrets.

## Secrets

Connector secrets are the Splunk HEC token and CA certificate, the Sumo Logic source URL, and the Security Lake external ID and access keys.

* Storage. Bifrost encrypts connector settings in its config store when config store encryption is on. When vault writes are turned on in [secret management](by-subject/bifrost/enterprise/bifrost-enterprise-secret-management.md), literal secrets are written to vault and the config store keeps only the vault path.
* Display. The dashboard and API never return a secret. They return it masked, showing only its first and last four characters, or the env. or vault. reference it came from.
* Saving a form without retyping secrets. Sending a masked value back unchanged keeps the stored secret.
* Changing the destination. A stored secret is only reused for the destination it was saved for. If you change where a Splunk connector sends events (the endpoint host or scheme, the CA certificate, or turning off certificate checks), you must enter the HEC token again. The same applies to the Security Lake external ID and access keys when the location, region, account ID or role changes. This stops someone with edit access from redirecting a saved credential to a server they control.
* References only from config.json. The dashboard and API reject env. and vault. references in connector secrets, including on test sends. A reference resolves a value from the gateway's environment or vault, so allowing it from the dashboard would let an editor send any gateway secret to an endpoint of their choice. Declare references in config.json instead. A connector loaded from config.json keeps its references when you save it from the dashboard, as long as its destination stays the same.

## Delivery

Each node in a cluster sends the events it records. Events reach the destination in batches.

| | Splunk and Sumo Logic | Security Lake |
| - | - | - |
| Batching | Every 2 seconds, or sooner when a batch reaches 1 MiB uncompressed. Batches are gzip compressed. | Every flush_interval_seconds (default 300), or sooner when 50,000 records are waiting. One Parquet object per event day per flush per node. |
| Retries | Up to 5 attempts per batch, starting 250 ms apart and doubling, on network errors, timeouts, HTTP 408, 429 and 5xx. Other 4xx answers are not retried. | Up to 5 attempts per object, 1, 2, 4 and 8 seconds apart. |
| Buffer per node | 8,192 events or 32 MiB waiting to send | 200,000 records or 128 MiB |
| Largest event | 1 MiB | 1 MiB |

Delivery is best effort. Events can be lost, and a batch sent again after a Splunk [indexer acknowledgement](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-splunk.md) timeout can arrive twice. When a batch still fails after its last attempt, or the buffer is full because the destination is down or slow, Bifrost drops those events and counts them as Dropped. Dropped events stay in the Bifrost audit log, so you can export and import them by hand. Bifrost does not replay them.

When you disable a connector, change its settings, or stop a node, Bifrost sends what it has buffered before it stops: up to 5 seconds for Splunk and Sumo Logic, and up to 10 seconds for Security Lake.

## Only high severity events

Turn on High severity only (high_severity_only: true) to forward only events with severity high. These are the changes with the largest effect, such as granting a role, creating an admin API key, changing an identity provider, changing audit log settings, or changing a connector. Routine changes such as creating a virtual key are info and are skipped. The Bifrost audit log still records every event.
