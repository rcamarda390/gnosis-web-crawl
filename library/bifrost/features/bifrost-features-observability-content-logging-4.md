---
title: "Content Logging: Retaining content in object storage"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/content-logging.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Content Logging: Retaining content in object storage."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-content-logging.md
  - by-subject/bifrost/features/bifrost-features-observability-content-logging-3.md
---

# Content Logging

> Source: https://docs.getbifrost.ai/features/observability/content-logging.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Content Logging: Retaining content in object storage.

## Retaining content in object storage

Disabling content logging normally drops content permanently. client.retain_content_in_object_storage offers a middle ground: content is kept in the object storage bucket but never served back.

```json theme={null}
{
  "client": {
    "enable_logging": true,
    "disable_content_logging": true,
    "retain_content_in_object_storage": true
  }
}
```

In the UI this is Retain Content in Object Storage, under Logs Settings. The toggle is disabled unless object storage is configured on the logs store.

When it is on and a request has content logging disabled, whether by the global setting, its virtual key, its project, or the x-bf-disable-content-logging header, Bifrost:

* writes a metadata-only database row, with payload fields and the content preview cleared,
* offloads the complete payload to object storage, marked hidden,
* and never hydrates that payload back on reads. The Logs UI and the Logs API show metadata only.

The content is readable only by someone with direct access to the storage bucket. That is a different access path, typically governed by your cloud IAM rather than by Bifrost roles. The result is that *retention* and *visibility* become separate decisions.

### Requirements and behavior

| Condition | Result |
| - | - |
| Content logging enabled | Normal behavior; the toggle has no effect |
| Content logging disabled, toggle off | Content is dropped entirely |
| Content logging disabled, toggle on, object storage configured | Content retained in the bucket, hidden from UI and API |
| Content logging disabled, toggle on, no object storage | Content is dropped entirely, and Bifrost logs a warning at startup |

## Interaction with other features

Raw byte storage. x-bf-store-raw-request-response only persists raw provider bodies when content logging is on for that request. With content logging off, raw bytes are dropped from the log row even if the header is set.

Guardrail redaction. When Enterprise redaction is enabled, redaction runs before persistence and before export, so connectors and object storage receive the redacted or placeholderized values. Reveal mappings stay on the Bifrost log row and are never exported. With disable_content_logging enabled, no reveal data is persisted at all. See [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).

Log exports. Offloaded payloads carry the same fields the log row would have carried. See [Log Exports](by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md).

## Choosing a configuration

Metadata only, everywhere. Set disable_content_logging: true on the client and on every connector. Confirm no connector is capturing headers you did not intend to export.

Metadata in Bifrost, content retained for security review. Set disable_content_logging: true and retain_content_in_object_storage: true, with object storage configured. Restrict bucket access to the reviewing team.

Content on by default, suppressed for sensitive traffic. Leave disable_content_logging: false, enable allow_per_request_content_storage_override, and send x-bf-disable-content-logging: true on the requests that need it.

Content in Bifrost, not in third-party tools. Leave the client setting off and set disable_content_logging: true on each connector.

Content off for one piece of work. Set disable_content_logging: true on its [project](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md) and keep allow_per_request_content_storage_override off. Every request scoped to it is then stored without content and stripped from connector export, whichever virtual key the caller uses. Keep retain_content_in_object_storage off as well if the content must not be persisted at all.
