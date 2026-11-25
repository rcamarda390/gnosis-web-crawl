---
title: "Guardrails: Providers (cont. 6)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Guardrails: Providers (cont. 6)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-5.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: Providers (cont. 6).

## Providers (cont. 6)

> [tab] Google Model Armor
>
> Calls Google Cloud Model Armor's template sanitize endpoints for prompt and response safety checks. Supports default_credential (Google ADC) and service_account_json authentication.
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 4
>         provider_name: "model-armor"
>         policy_name: "model-armor-prod"
>         enabled: true
>         timeout: 30
>         config:
>           # Required fields
>           project_id: "env.GCP_PROJECT_ID"
>           location: "env.GCP_LOCATION"
>           template_id: "env.GMA_TEMPLATE_ID"
>
>           # Auth: default_credential (Google ADC)
>           auth_type: "default_credential"
>
>           # Auth: service_account_json (alternative)
>           # auth_type: "service_account_json"
>           # service_account_json: "env.GOOGLE_MODEL_ARMOR_SERVICE_ACCOUNT_JSON"
>
>           # Optional proxy or custom endpoint. Usually leave unset.
>           # base_url: "env.GOOGLE_MODEL_ARMOR_BASE_URL"
> ```

> [tab] CrowdStrike AIDR
>
> Calls CrowdStrike AIDR's guard_chat_completions endpoint for policy-driven AI threat detection, blocking, and redaction.
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 4
>         provider_name: "crowdstrike-aidr"
>         policy_name: "crowdstrike-aidr-prod"
>         enabled: true
>         timeout: 30
>         config:
>           api_key: "env.CS_AIDR_TOKEN"
>           base_url: "env.CS_AIDR_BASE_URL"
>           app_id: "bifrost-production"
>           collector_instance_id: "prod-us-east-1"
> ```
>
> base_url is optional and defaults to https://api.crowdstrike.com/aidr/aiguard. Bifrost appends /v1/guard_chat_completions, so the base URL can be the collector base URL rather than the full endpoint URL.

## Providers (cont. 7)

> [tab] Patronus AI
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 5
>         provider_name: "patronus-ai"
>         policy_name: "patronus-eval"
>         enabled: true
>         timeout: 30
>         config:
>           api_key: "env.PATRONUS_API_KEY"
>           base_url: "https://api.patronus.ai"    # optional custom endpoint  (env.* supported)
>           evaluators:
>             - evaluator: "pii"
>               explain_strategy: "on-fail"
>             - evaluator: "judge"
>               criteria: "patronus:is-concise"
>               explain_strategy: "on-fail"
>           capture: "none"                        # none | fails-only | all
> ```

> [tab] Gray Swan
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 6
>         provider_name: "grayswan"
>         policy_name: "grayswan-jailbreak"
>         enabled: true
>         timeout: 15
>         config:
>           api_key: "env.GRAYSWAN_API_KEY"
>           base_url: "env.GRAYSWAN_BASE_URL"     # optional custom endpoint  (env.* supported)
>           reasoning_mode: "standard"             # standard | fast | off  (env.* supported)
>
>           # Plain-value fields (no env.* support)
>           violation_threshold: 0.7              # 0.0–1.0; higher = more permissive
>           policy_id: "YOUR_GRAYSWAN_POLICY_ID"    # required: single policy ID
>           policy_ids: []                         # optional: multiple policy IDs
>           rules: {}                              # optional: inline rule map
> ```
>
> Gray Swan requests automatically include sanitized incoming request headers in Gray Swan metadata.headers; no extra Helm value is required. Credential-bearing headers such as authorization, x-api-key, API-key variants, cookies, and grayswan-api-key are excluded, while non-sensitive context headers such as x-request-id, traceparent, x-tenant-id, content-type, and content-length are included when present.
