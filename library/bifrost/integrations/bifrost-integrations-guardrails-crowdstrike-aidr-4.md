---
title: "CrowdStrike AIDR: Policy Outcomes"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use CrowdStrike AIDR: Policy Outcomes."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-crowdstrike-aidr.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-crowdstrike-aidr-3.md
---

# CrowdStrike AIDR

> Source: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CrowdStrike AIDR: Policy Outcomes.

## Policy Outcomes

Bifrost maps the AIDR response into Bifrost guardrail behavior like this:

| AIDR response | Bifrost behavior |
| - | - |
| result.blocked: true | Blocks with GUARDRAIL_INTERVENED. The error reason uses AIDR display_message, top-level summary, or result summary, in that order. |
| result.blocked: false, result.transformed: true, valid guard_output | Allows the request/response but replaces the original text with the transformed AIDR output. |
| result.blocked: false, result.transformed: false | Allows the original content unchanged. |
| Missing result, malformed response, timeout, non-2xx response, or transformed output count mismatch | Treats the provider call as failed. Check Bifrost logs for the exact guardrail error. |

Bifrost also records AIDR usage metadata for logs and spans:

* Evaluated AIDR policy name
* Whether AIDR blocked the interaction
* Whether AIDR transformed the content
* Detector count
* Detector names

## Blocked Error Response

When CrowdStrike AIDR blocks content, Bifrost returns HTTP 400 with type: "guardrail_intervention". The error message uses the AIDR-provided reason when available.

For an input guardrail, the LLM request is not sent to the model. For an output guardrail, the model response is replaced by the error response.

Trimmed example:

```json theme={null}
{
  "type": "guardrail_intervention",
  "is_bifrost_error": false,
  "status_code": 400,
  "error": {
    "type": "guardrail_intervention",
    "message": "Blocked by CrowdStrike AIDR policy: Malicious Prompt was detected and blocked."
  },
  "extra_fields": {
    "request_type": "chat_completion"
  }
}
```

If AIDR does not return a display message or summary, the message is:

```text theme={null}
Blocked by CrowdStrike AIDR policy
```

> [!NOTE]
>
> CrowdStrike AIDR inspects and can block streaming output after Bifrost accumulates the complete response. Streaming output transformation or redaction is not supported: if AIDR returns transformed: true for a streaming response, Bifrost ends the stream rather than applying guard_output.

## Useful Rule Patterns

Run AIDR only for external-user traffic:

```text theme={null}
headers["x-user-type"] == "external"
```

Run AIDR only for production virtual keys:

```text theme={null}
headers["x-bf-vk"] == "prod"
```

Run AIDR only for a specific provider or model:

```text theme={null}
provider == "openai" && model.startsWith("gpt-4")
```

Run AIDR on all requests while limiting historical context sent to AIDR:

```json theme={null}
{
  "celExpression": "true",
  "applyTo": "both",
  "maxTurnsToSend": 8
}
```

## Troubleshooting

| Symptom | What to check |
| - | - |
| AIDR does not block a prompt | Confirm the AIDR policy action is set to block. Bifrost does not independently block on detector findings when blocked is false. |
| Redaction does not appear | Confirm AIDR returned transformed: true with guard_output.messages. Bifrost only rewrites content when the transformed output count matches the original text count. |
| AIDR returns 401 or 403 | Check the collector token and make sure Bifrost is using the token for the correct AIDR collector. |
| AIDR request times out | Increase the provider or rule timeout, reduce the conversation history with maxTurnsToSend, or narrow the CEL rule so fewer large requests are evaluated. |
| No AIDR findings are easy to correlate | Set app_id and collector_instance_id, and use Bifrost request logs/spans alongside the AIDR Findings page. |

For general rule and profile concepts, see [Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md). For direct config.json setup, see [Guardrails in config.json](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md).
