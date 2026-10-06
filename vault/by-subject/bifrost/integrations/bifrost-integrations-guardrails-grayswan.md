---
title: "Gray Swan Cygnal"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/grayswan.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Gray Swan Cygnal."
relates_to: ["bifrost-integrations-guardrails-grayswan-2"]
---

# Gray Swan Cygnal

> Source: https://docs.getbifrost.ai/integrations/guardrails/grayswan.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Gray Swan Cygnal.

> Integrate Gray Swan Cygnal Monitor with Bifrost for AI safety monitoring with natural language rule definitions, violation scoring, and advanced threat detection.

Bifrost integrates with **Gray Swan Cygnal Monitor** to provide AI safety monitoring with natural language rule definitions and advanced threat detection capabilities. This page covers the configuration and capabilities of the Gray Swan Cygnal guardrail provider.

<img src="https://mintcdn.com/bifrost/7-e0pMZ8jGgd-Kc4/media/guardrails/gray-swan-config-on-bifrost.png?fit=max&auto=format&n=7-e0pMZ8jGgd-Kc4&q=85&s=53a53b6b2441f3fca43587d781ee77e1" alt="Gray Swan configuration form" width="1928" height="2082" data-path="media/guardrails/gray-swan-config-on-bifrost.png" />

## Capabilities

* **Violation Scoring**: Continuous 0-1 scale violation detection with configurable thresholds
* **Custom Natural Language Rules**: Define safety rules in plain English without code
* **Policy Management**: Use pre-built policies from Gray Swan platform or create custom ones
* **Indirect Prompt Injection (IPI) Detection**: Identify hidden instructions in user inputs
* **Mutation Detection**: Detect attempts to manipulate or alter content
* **Reasoning Modes**: Choose from fast ("off"), balanced ("hybrid"), or thorough ("thinking") analysis

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| `api_key` | string | Yes | - | Gray Swan API key |
| `base_url` | string | No | `https://api.grayswan.ai` | Gray Swan API base URL. Bifrost accepts either the API root or a URL that already ends in `/cygnal/monitor`. |
| `violation_threshold` | number | No | 0.5 | Score threshold (0-1) for triggering intervention. Lower values are more strict. |
| `reasoning_mode` | enum | No | "off" | Analysis depth: `off` (fastest), `hybrid` (balanced), or `thinking` (most thorough) |
| `policy_id` | string | Yes | - | Required policy ID from the Gray Swan platform. Gray Swan rejects monitor requests that omit it. |
| `policy_ids` | array | No | - | Multiple policy IDs for aggregated rule evaluation |
| `rules` | object | No | - | Custom natural language rules as key-value pairs |
| `timeout` | integer | No | provider default | Provider execution timeout in seconds. |

`policy_id` is mandatory even when you define custom `rules`; Gray Swan does not apply a default policy. The Bifrost configuration **Name** is only a local profile name and is not a Gray Swan policy ID. Create or select a policy in Gray Swan and copy its ID into Bifrost.

## Request Header Metadata

For each Gray Swan monitor call, Bifrost includes sanitized incoming request headers in Gray Swan `metadata.headers`. This gives Gray Swan request context for correlation and policy analysis, such as `x-request-id`, `x-correlation-id`, `traceparent`, `x-tenant-id`, `x-org-id`, `content-type`, and `content-length`.

Credential-bearing headers are excluded. Bifrost does not send `authorization`, `proxy-authorization`, `x-api-key`, `api-key`, `x-goog-api-key`, `x-bf-vk`, `x-bf-api-key`, `x-bf-api-key-id`, `cookie`, `set-cookie`, or `grayswan-api-key` in Gray Swan metadata.

This is metadata only: these values are added to the JSON body sent to Gray Swan, not forwarded as outbound HTTP headers, and they cannot override the configured Gray Swan API key.

```json theme={null}
{
  "metadata": {
    "headers": {
      "x-request-id": "req-123",
      "traceparent": "00-...",
      "x-tenant-id": "tenant-123",
      "content-type": "application/json"
    }
  }
}
```
