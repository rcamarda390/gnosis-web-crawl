---
title: "Guardrails: Providers (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Guardrails: Providers (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-3.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: Providers (cont. 2).

## Providers (cont. 2)

> [tab] Prompt Guardrails
>
> Uses a configured Bifrost LLM provider and model to evaluate text against a natural-language policy. The judge model must support Chat Completions or the Responses API; structured-output (response_format) support is not required. Bifrost prefers Chat Completions when the model supports both.
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 3,
>         "provider_name": "prompt-guardrail",
>         "policy_name": "block-medical-diagnoses",
>         "enabled": true,
>         "timeout": 30,
>         "config": {
>           "judge_provider": "openai",
>           "judge_model": "gpt-4o-mini",
>           "rule": "Block responses that provide a definitive medical diagnosis for an individual.",
>           "max_output_tokens": 1000
>         }
>       }
>     ]
>   }
> }
> ```
>
> Prompt Guardrails returns binary allow or block decisions, judged by an LLM or, with judge_type: "decision", by a decision model. It adds judge-model latency and token cost, and it does not inspect image pixels or binary files. See [Prompt Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails.md) for model requirements, verification, failure behavior, and policy-writing guidance.

## Providers (cont. 3)

> [tab] Presidio
>
> Calls a Microsoft Presidio Analyzer service for PII detection. Use action: "redact" to apply Bifrost-managed redaction to Presidio findings.
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 3,
>         "provider_name": "presidio",
>         "policy_name": "presidio-pii-redaction",
>         "enabled": true,
>         "timeout": 10,
>         "config": {
>           "analyzer_url": "https://presidio.company.com",
>           "api_key": "env.PRESIDIO_API_KEY",
>           "language": "en",
>           "score_threshold": 0.75,
>           "entities": ["EMAIL_ADDRESS", "PHONE_NUMBER", "PERSON"],
>           "action": "redact",
>           "redaction_strategy": "replace",
>           "redaction_mode": "runtime_reversible"
>         }
>       }
>     ]
>   }
> }
> ```
>
> See [Microsoft Presidio](by-subject/bifrost/integrations/bifrost-integrations-guardrails-presidio.md) for provider setup details.

## Providers (cont. 4)

> [tab] Azure AI Language PII
>
> Calls Azure AI Language PII Entity Recognition. This is separate from Azure Content Safety and is focused on PII categories.
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 4,
>         "provider_name": "azure-pii",
>         "policy_name": "azure-language-pii-redaction",
>         "enabled": true,
>         "timeout": 10,
>         "config": {
>           "endpoint": "env.AZURE_LANGUAGE_ENDPOINT",
>           "auth_type": "api_key",
>           "api_key": "env.AZURE_LANGUAGE_KEY",
>           "language": "en",
>           "domain": "none",
>           "pii_categories": ["Email", "PhoneNumber", "USSocialSecurityNumber"],
>           "action": "redact",
>           "redaction_strategy": "replace",
>           "redaction_mode": "runtime_reversible",
>           "logging_opt_out": true
>         }
>       }
>     ]
>   }
> }
> ```
>
> See [Azure AI Language PII](by-subject/bifrost/integrations/bifrost-integrations-guardrails-azure-language-pii.md) for authentication modes and category filtering.
