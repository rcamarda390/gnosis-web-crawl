---
title: "Guardrails: Providers (cont. 7)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Guardrails: Providers (cont. 7)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-5.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: Providers (cont. 7).

## Providers (cont. 7)

> [tab] Google Model Armor
>
> Calls Google Cloud Model Armor's template sanitize endpoints for prompt and response safety checks. Supports default_credential (Google ADC) and service_account_json authentication.
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 4,
>         "provider_name": "model-armor",
>         "policy_name": "model-armor-prod",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "project_id": "env.GCP_PROJECT_ID",
>           "location": "env.GCP_LOCATION",
>           "template_id": "env.GMA_TEMPLATE_ID",
>
>           "auth_type": "default_credential"
>         }
>       }
>     ]
>   }
> }
> ```
>
> For auth_type: "service_account_json":
>
> ```json theme={null}
> {
>   "auth_type": "service_account_json",
>   "service_account_json": "env.GOOGLE_MODEL_ARMOR_SERVICE_ACCOUNT_JSON"
> }
> ```
>
> base_url is optional. Leave it unset to use the regional Model Armor endpoint derived from location; set it only for a proxy or custom endpoint.

> [tab] CrowdStrike AIDR
>
> Calls CrowdStrike AIDR's guard_chat_completions endpoint for policy-driven AI threat detection, blocking, and redaction.
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 4,
>         "provider_name": "crowdstrike-aidr",
>         "policy_name": "crowdstrike-aidr-prod",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "api_key": "env.CS_AIDR_TOKEN",
>           "base_url": "env.CS_AIDR_BASE_URL",
>           "app_id": "bifrost-production",
>           "collector_instance_id": "prod-us-east-1"
>         }
>       }
>     ]
>   }
> }
> ```
>
> base_url is optional and defaults to https://api.crowdstrike.com/aidr/aiguard. Bifrost appends /v1/guard_chat_completions, so the base URL can be the collector base URL rather than the full endpoint URL.

## Providers (cont. 8)

> [tab] Patronus AI
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 5,
>         "provider_name": "patronus-ai",
>         "policy_name": "patronus-eval",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "api_key": "env.PATRONUS_API_KEY",
>           "base_url": "https://api.patronus.ai",
>           "evaluators": [
>             {
>               "evaluator": "pii",
>               "explain_strategy": "on-fail"
>             },
>             {
>               "evaluator": "judge",
>               "criteria": "patronus:is-concise",
>               "explain_strategy": "on-fail"
>             }
>           ],
>           "capture": "none"
>         }
>       }
>     ]
>   }
> }
> ```

> [tab] Gray Swan
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 6,
>         "provider_name": "grayswan",
>         "policy_name": "grayswan-jailbreak",
>         "enabled": true,
>         "timeout": 15,
>         "config": {
>           "api_key": "env.GRAYSWAN_API_KEY",
>           "base_url": "env.GRAYSWAN_BASE_URL",
>           "reasoning_mode": "standard",
>           "violation_threshold": 0.7,
>           "policy_id": "YOUR_GRAYSWAN_POLICY_ID",
>           "policy_ids": [],
>           "rules": {}
>         }
>       }
>     ]
>   }
> }
> ```
>
> Gray Swan requests automatically include sanitized incoming request headers in Gray Swan metadata.headers; no extra config field is required. Credential-bearing headers such as authorization, x-api-key, API-key variants, cookies, and grayswan-api-key are excluded, while non-sensitive context headers such as x-request-id, traceparent, x-tenant-id, content-type, and content-length are included when present.
