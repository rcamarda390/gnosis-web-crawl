---
title: "Guardrails: Providers (cont. 10)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Guardrails: Providers (cont. 10)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-7.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Guardrails: Providers (cont. 10).

## Providers (cont. 10)

> [tab] Noma Security
>
> Calls Noma Security AI-DR. The Runtime Protection profile assigned to the Noma application decides whether content is allowed, alerted on, masked, or blocked. Bifrost renders masked values with the configured redaction strategy and mode.
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 11
>         provider_name: "noma-security"
>         policy_name: "noma-production"
>         enabled: true
>         timeout: 30
>         config:
>           client_id: "env.NOMA_CLIENT_ID"
>           client_secret: "env.NOMA_CLIENT_SECRET"
>           application_id: "bifrost-production"
>           base_url: "https://api.noma.security"
>           redaction_strategy: "replace"
>           redaction_mode: "runtime"
> ```
>
> base_url is optional and defaults to https://api.noma.security. Use your Noma regional endpoint or broker URL when needed. See [Noma Security](by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security.md) for setup, streaming behavior, and supported content.

> [tab] Dash Security
>
> Calls Dash Security at <base_url>/guardrail. The Interactions policies in your Dash console decide whether content is allowed, redacted, or blocked.
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 12
>         provider_name: "dash-security"
>         policy_name: "dash-production"
>         enabled: true
>         timeout: 30
>         config:
>           base_url: "env.DASH_BASE_URL"
>           api_key: "env.DASH_API_KEY"
> ```
>
> base_url is the full base URL of your Bifrost integration from the Dash console, ending in the integration ID. See [Dash Security](by-subject/bifrost/integrations/bifrost-integrations-guardrails-dash-security.md) for setup and supported content.

## Providers (cont. 11)

> [tab] A10 Guardrails
>
> Calls an A10 Guardrails firewall at <base_url>/v1/validateParsedText. A10 blocks content or returns rewritten text, which Bifrost applies in place.
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 10
>         provider_name: "a10"
>         policy_name: "a10-production"
>         enabled: true
>         timeout: 30
>         config:
>           base_url: "https://firewall.example.com"
>           client_id: "env.A10_CLIENT_ID"
> ```
>
> base_url is the firewall origin only; Bifrost appends /v1/validateParsedText. See [A10 Guardrails](by-subject/bifrost/integrations/bifrost-integrations-guardrails-a10.md) for decision mapping and supported content.

## Environment Variable Support

Any field marked env.\* supported below accepts a bare "env.VAR_NAME" string in addition to a literal value. Bifrost resolves the variable from the process environment at startup. Fields marked plain only must be a literal value (boolean, number, array, or string).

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
