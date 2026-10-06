---
title: "Repello Argus: Verdicts and Outcomes"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/repello-argus.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Repello Argus: Verdicts and Outcomes."
relates_to: ["bifrost-integrations-guardrails-repello-argus", "bifrost-integrations-guardrails-repello-argus-2"]
---

# Repello Argus

> Source: https://docs.getbifrost.ai/integrations/guardrails/repello-argus.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Repello Argus: Verdicts and Outcomes.

## Verdicts and Outcomes

| Argus verdict | Bifrost behavior |
| - | - |
| `passed` | Allows content unchanged. |
| `flagged` | Allows content and records the flagged assessment in the LLM log's **Plugin logs**. |
| `blocked` | Returns a `GUARDRAIL_INTERVENED` error. The error includes the policy names returned by Argus when available. |
| Provider error, timeout, malformed response, or unknown verdict | Records the provider failure and continues the request or response under Bifrost's fail-open behavior. |

For example, an asset that blocks prompt injection can produce:

```json theme={null}
{
  "type": "guardrail_intervention",
  "status_code": 400,
  "error": {
    "type": "guardrail_intervention",
    "message": "Blocked by Repello Argus policy: prompt_injection_detection"
  }
}
```

A `flagged` verdict does not interrupt the request. Open the LLM log and inspect **Plugin logs** to see the guardrail result, including the phase, rule, configured provider, reason, and Argus policy assessment. For example:

```
[input] rule "repello-argus-input" (provider: repello-argus-production) → NONE
reason: "Repello Argus flagged content"
assessment: policy_violation_detection; prompt_injection_detection; banned_topics_detection
```

## Supported Content and Limitations

Repello Argus scans text extracted from Bifrost requests and responses. Configure the appropriate Argus asset policies to detect and enforce prompt injection, system prompt leakage, unsafe content, PII, secrets, toxicity, banned topics, competitor mentions, and organization policy violations.

* **Images and files:** This integration does not send image or file content to Argus. The Argus analysis endpoints used by Bifrost accept a text `prompt` or `response` field.

For shared rule behavior, CEL scoping, streaming replay, and audit logging, see [Guardrails](/enterprise/guardrails).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
