---
title: "Guardrails: Providers (cont. 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Guardrails: Providers (cont. 4)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-4.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: Providers (cont. 4).

## Providers (cont. 4)

> [tab] AWS Bedrock
>
> Supports three auth modes: keys (static credentials), api_key (Bedrock API key), and iam_role (ambient IAM/IRSA - no explicit credentials required).
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 2
>         provider_name: "bedrock"
>         policy_name: "content-filter"
>         enabled: true
>         timeout: 15
>         config:
>           # Required fields
>           guardrail_arn: "env.BEDROCK_GUARDRAIL_ARN"
>           guardrail_version: "DRAFT"           # or a published version number
>           region: "env.AWS_REGION"
>
>           # Auth: keys (default)
>           auth_type: "keys"
>           access_key: "env.AWS_ACCESS_KEY_ID"
>           secret_key: "env.AWS_SECRET_ACCESS_KEY"
>           session_token: "env.AWS_SESSION_TOKEN"  # optional
>
>           # Auth: api_key (alternative)
>           # auth_type: "api_key"
>           # bedrock_api_key: "env.BEDROCK_API_KEY"
>
>           # Auth: iam_role (ambient - no credentials needed)
>           # auth_type: "iam_role"
>           # role_arn: "env.AWS_ROLE_ARN"          # optional: assume specific role
>           # external_id: "env.AWS_EXTERNAL_ID"    # optional
>           # session_name: "env.AWS_SESSION_NAME"  # optional
>
> ```

## Providers (cont. 5)

> [tab] Azure Content Safety
>
> Supports three auth modes: api_key, default_credential (managed identity / Azure CLI), and entra_id (service principal).
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 3
>         provider_name: "azure"
>         policy_name: "azure-content-safety"
>         enabled: true
>         timeout: 10
>         config:
>           # Required field
>           endpoint: "env.AZURE_CONTENT_SAFETY_ENDPOINT"
>
>           # Auth: api_key (default)
>           auth_type: "api_key"
>           api_key: "env.AZURE_CONTENT_SAFETY_KEY"
>
>           # Auth: default_credential (managed identity / Azure CLI - no credentials needed)
>           # auth_type: "default_credential"
>
>           # Auth: entra_id (service principal)
>           # auth_type: "entra_id"
>           # client_id: "env.AZURE_CLIENT_ID"
>           # client_secret: "env.AZURE_CLIENT_SECRET"
>           # tenant_id: "env.AZURE_TENANT_ID"
>
>           # Feature toggles (plain booleans - no env.* support)
>           analyze_enabled: true
>           analyze_severity_threshold: "medium"   # low | medium | high  (env.* supported)
>           jailbreak_shield_enabled: true
>           indirect_attack_shield_enabled: true
>           copyright_enabled: false
>           text_blocklist_enabled: false
>           blocklist_names: []
> ```
