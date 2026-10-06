---
title: "CrowdStrike AIDR: Configuration (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use CrowdStrike AIDR: Configuration (cont. 2)."
relates_to: ["bifrost-integrations-guardrails-crowdstrike-aidr", "bifrost-integrations-guardrails-crowdstrike-aidr-3", "bifrost-integrations-guardrails-crowdstrike-aidr-5"]
---

# CrowdStrike AIDR

> Source: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CrowdStrike AIDR: Configuration (cont. 2).

## Configuration (cont. 2)

  <Tab title="Helm">
    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 70
            provider_name: "crowdstrike-aidr"
            policy_name: "crowdstrike-aidr-prod"
            enabled: true
            timeout: 30
            config:
              api_key: "env.CS_AIDR_TOKEN"
              base_url: "env.CS_AIDR_BASE_URL"
              app_id: "bifrost-production"
              collector_instance_id: "prod-us-east-1"

        rules:
          - id: 701
            name: "crowdstrike-aidr-all-chat"
            description: "Run CrowdStrike AIDR on prompts and completions"
            enabled: true
            cel_expression: "true"
            apply_to: "both"
            sampling_rate: 100
            timeout: 60
            send_all_conversation_turns: false
            max_turns_to_send: 8
            provider_config_ids: [70]
    ```
  </Tab>
</Tabs>

## Policy Outcomes

Bifrost maps the AIDR response into Bifrost guardrail behavior like this:

| AIDR response | Bifrost behavior |
| - | - |
| `result.blocked: true` | Blocks with `GUARDRAIL_INTERVENED`. The error reason uses AIDR `display_message`, top-level `summary`, or result `summary`, in that order. |
| `result.blocked: false`, `result.transformed: true`, valid `guard_output` | Allows the request/response but replaces the original text with the transformed AIDR output. |
| `result.blocked: false`, `result.transformed: false` | Allows the original content unchanged. |
| Missing `result`, malformed response, timeout, non-2xx response, or transformed output count mismatch | Treats the provider call as failed. Check Bifrost logs for the exact guardrail error. |

Bifrost also records AIDR usage metadata for logs and spans:

* Evaluated AIDR policy name
* Whether AIDR blocked the interaction
* Whether AIDR transformed the content
* Detector count
* Detector names

## Blocked Error Response

When CrowdStrike AIDR blocks content, Bifrost returns HTTP `400` with `type: "guardrail_intervention"`. The error message uses the AIDR-provided reason when available.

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

<Note>
  CrowdStrike AIDR inspects and can block streaming output after Bifrost accumulates the complete response. Streaming output transformation or redaction is not supported: if AIDR returns `transformed: true` for a streaming response, Bifrost ends the stream rather than applying `guard_output`.
</Note>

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
