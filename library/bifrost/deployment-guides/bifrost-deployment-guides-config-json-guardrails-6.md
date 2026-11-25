---
title: "Guardrails: Providers (cont. 12)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Guardrails: Providers (cont. 12)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-7.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: Providers (cont. 12).

## Providers (cont. 12)

> [tab] Noma Security
>
> Calls Noma Security AI-DR. The Runtime Protection profile assigned to the Noma application decides whether content is allowed, alerted on, masked, or blocked. Bifrost renders masked values with the configured redaction strategy and mode.
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 11,
>         "provider_name": "noma-security",
>         "policy_name": "noma-production",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "client_id": "env.NOMA_CLIENT_ID",
>           "client_secret": "env.NOMA_CLIENT_SECRET",
>           "application_id": "bifrost-production",
>           "base_url": "https://api.noma.security",
>           "redaction_strategy": "replace",
>           "redaction_mode": "runtime"
>         }
>       }
>     ]
>   }
> }
> ```
>
> base_url is optional and defaults to https://api.noma.security. Use your Noma regional endpoint or broker URL when needed. See [Noma Security](by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security.md) for setup, streaming behavior, and supported content.

> [tab] A10 Guardrails
>
> Calls an A10 Guardrails firewall at <base_url>/v1/validateParsedText. A10 blocks content or returns rewritten text, which Bifrost applies in place.
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 10,
>         "provider_name": "a10",
>         "policy_name": "a10-production",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "base_url": "https://firewall.example.com",
>           "client_id": "env.A10_CLIENT_ID"
>         }
>       }
>     ]
>   }
> }
> ```
>
> base_url is the firewall origin only; Bifrost appends /v1/validateParsedText. See [A10 Guardrails](by-subject/bifrost/integrations/bifrost-integrations-guardrails-a10.md) for decision mapping and supported content.

## Provider Fields

| Field | Required | Description |
| - | - | - |
| id | Yes | Unique integer ID - referenced by rules via provider_config_ids |
| provider_name | Yes | Backend: "regex", "secrets", "prompt-guardrail", "presidio", "azure-pii", "bedrock", "azure", "model-armor", "crowdstrike-aidr", "patronus-ai", "grayswan", "lakera", "repelloai-argus", "singulr-ai", "noma-security", "a10" |
| policy_name | Yes | Human-readable policy label |
| enabled | Yes | true to activate |
| timeout | No | Execution timeout in seconds |
| config | No | Provider-specific configuration object |

## Environment Variable Support

Any field marked env.\* supported accepts a bare "env.VAR_NAME" string in addition to a literal value. Bifrost resolves the variable from the process environment at startup. Fields marked plain only must be a literal value (boolean, number, array, or string).

## AWS Bedrock

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| guardrail_arn | Yes | Yes | ARN of the Bedrock guardrail |
| guardrail_version | Yes | Yes | "DRAFT" or a published version number |
| region | Yes | Yes | AWS region (e.g. "us-east-1") |
| auth_type | No | Yes | "keys" (default) \| "api_key" \| "iam_role" |
| access_key | Conditional | Yes | Required when auth_type="keys" |
| secret_key | Conditional | Yes | Required when auth_type="keys" |
| session_token | No | Yes | Optional temporary session token |
| bedrock_api_key | Conditional | Yes | Required when auth_type="api_key" |
| role_arn | No | Yes | IAM role ARN to assume (optional, auth_type="iam_role") |
| external_id | No | Yes | External ID for role assumption |
| session_name | No | Yes | Session name for role assumption |
| timeout | No | Plain only | Execution timeout in seconds |
