---
title: "Google Model Armor: Configuration (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Google Model Armor: Configuration (cont. 2)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-google-model-armor.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-google-model-armor-3.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-google-model-armor-5.md
---

# Google Model Armor

> Source: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Google Model Armor: Configuration (cont. 2).

## Configuration (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 80,
>         "provider_name": "model-armor",
>         "policy_name": "model-armor-prod",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "auth_type": "default_credential",
>           "project_id": "env.GCP_PROJECT_ID",
>           "location": "env.GCP_LOCATION",
>           "template_id": "env.GMA_TEMPLATE_ID"
>         }
>       }
>     ],
>     "guardrail_rules": [
>       {
>         "id": 801,
>         "name": "model-armor-gpt-input",
>         "description": "Run Google Model Armor on GPT prompts",
>         "enabled": true,
>         "cel_expression": "model == 'gpt-5.4'",
>         "apply_to": "input",
>         "sampling_rate": 100,
>         "timeout": 60,
>         "provider_config_ids": [80]
>       }
>     ]
>   }
> }
> ```
>
> Service account key JSON:
>
> ```json theme={null}
> {
>   "auth_type": "service_account_json",
>   "project_id": "env.GCP_PROJECT_ID",
>   "location": "env.GCP_LOCATION",
>   "template_id": "env.GMA_TEMPLATE_ID",
>   "service_account_json": "env.GOOGLE_MODEL_ARMOR_SERVICE_ACCOUNT_JSON"
> }
> ```

## Configuration (cont. 3)

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 80
>         provider_name: "model-armor"
>         policy_name: "model-armor-prod"
>         enabled: true
>         timeout: 30
>         config:
>           auth_type: "default_credential"
>           project_id: "env.GCP_PROJECT_ID"
>           location: "env.GCP_LOCATION"
>           template_id: "env.GMA_TEMPLATE_ID"
>
>     rules:
>       - id: 801
>         name: "model-armor-gpt-input"
>         description: "Run Google Model Armor on GPT prompts"
>         enabled: true
>         cel_expression: "model == 'gpt-5.4'"
>         apply_to: "input"
>         sampling_rate: 100
>         timeout: 60
>         provider_config_ids: [80]
> ```
>
> Service account key JSON:
>
> ```yaml theme={null}
> config:
>   auth_type: "service_account_json"
>   project_id: "env.GCP_PROJECT_ID"
>   location: "env.GCP_LOCATION"
>   template_id: "env.GMA_TEMPLATE_ID"
>   service_account_json: "env.GOOGLE_MODEL_ARMOR_SERVICE_ACCOUNT_JSON"
> ```

## Policy Outcomes

| Model Armor result | Bifrost behavior |
| - | - |
| filterMatchState: "NO_MATCH_FOUND" | Allows original content unchanged. |
| Blocking filter match, such as RAI, prompt injection, CSAM, malicious URI, or SDP inspect-only | Blocks with GUARDRAIL_INTERVENED. |
| SDP de-identify match with transformed text | Allows the request/response and replaces the original text with the transformed text. |
| invocationResult: "FAILURE", missing sanitizationResult, timeout, non-2xx response, or malformed response | Treats the provider call as failed. Check Bifrost logs for the exact error. |

Bifrost records Model Armor usage metadata for logs and spans:

* Evaluated text count
* Matched text count
* Transformed text count
* Blocking filter names
* Invocation result values

## Blocked Error Response

When Google Model Armor blocks content, Bifrost returns HTTP 400 with type: "guardrail_intervention".

Trimmed example:

```json theme={null}
{
  "type": "guardrail_intervention",
  "is_bifrost_error": false,
  "status_code": 400,
  "error": {
    "type": "guardrail_intervention",
    "message": "Blocked by Google Model Armor policy: matched pi_and_jailbreak"
  },
  "extra_fields": {
    "request_type": "chat_completion"
  }
}
```

If Model Armor reports a match without a specific mapped filter name, the message is:

```text theme={null}
Blocked by Google Model Armor policy
```

> [!NOTE]
>
> For streaming output, Bifrost holds the complete response before Model Armor evaluates it, then applies a permitted transformation before replay. This adds holdback latency and avoids evaluating incomplete tool-call arguments.
