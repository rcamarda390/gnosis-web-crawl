---
title: "Redaction Modes: Reveal"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/redaction.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Redaction Modes: Reveal."
relates_to: ["bifrost-enterprise-guardrails-redaction", "bifrost-enterprise-guardrails-redaction-2", "bifrost-enterprise-guardrails-redaction-4"]
---

# Redaction Modes

> Source: https://docs.getbifrost.ai/enterprise/guardrails/redaction.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Redaction Modes: Reveal.

## Reveal

Reveal is Enterprise-only and applies only to Bifrost logs.

Users need the `Logs:Reveal` permission to reveal original values for a log that has reversible redaction data. When the caller has that permission, the log detail response can include the placeholder mapping for that log, for example:

```json theme={null}
{
  "redaction_mapping": {
    "input": {
      "EMAIL-1": "alex@example.com"
    },
    "output": {
      "PHONE_NUMBER-1": "+1 555 0100"
    }
  }
}
```

Important details:

* Reveal is scoped to Bifrost logs, not external destinations.
* The mapping is stored with the log row and is deleted when the log row is deleted.
* When an encryption key is configured, the mapping is encrypted before storage.
* The reveal response is marked `Cache-Control: no-store`.
* Data Access Control still applies when fetching or revealing a log.

<Warning>
  If content logging is disabled, Bifrost does not persist LLM request/response or MCP argument/result content, or redaction reveal data for that log. In that setup, there is nothing to reveal later.
</Warning>

## Connector Exports

For trace-export connectors, Bifrost applies raw-to-placeholder replacements before the completed trace is exported.

This keeps exported span content aligned with Bifrost log redaction for reversible modes, while keeping the reversible mapping inside Bifrost.

| Destination type | Behavior |
| - | - |
| Trace-export connectors such as OpenTelemetry, Datadog, Kafka, Pub/Sub, and BigQuery | Receive redacted or placeholderized content. The reveal mapping is not exported. |
| Prometheus metrics | No request/response content is exported, so there is no redaction payload to apply. |
| Bifrost logs | Store redacted content and, for reversible modes, the reveal mapping. |

<Note>
  This section describes Bifrost's completed-trace export path. Integrations that do not consume completed Bifrost traces should not be assumed to receive the same connector redaction behavior.
</Note>

## Provider Defaults

| Provider | Default action | Default strategy | Default mode |
| - | - | - | - |
| Custom Regex | `block` | `replace` | `runtime` |
| Secrets Detection | `block` | `replace` | `runtime` |
| Microsoft Presidio | `detect_only` | `replace` | `runtime` |
| Azure AI Language PII | `detect_only` | `replace` | `runtime` |
| Check Point's AI Agent Security | `block` | `replace` | `runtime` |
| Singulr AI | Singulr policy decision | `replace` | `runtime` |

For providers with Bifrost action controls, set `action: "redact"` explicitly. Relying on defaults is usually the wrong move here, especially for Presidio and Azure AI Language PII. Configure the `redact` decision in Singulr for Singulr AI profiles.
