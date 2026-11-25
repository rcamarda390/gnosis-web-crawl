---
title: "Patronus AI: Configuration (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/patronus-ai.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Patronus AI: Configuration (cont. 2)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-patronus-ai.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-patronus-ai-2.md
---

# Patronus AI

> Source: https://docs.getbifrost.ai/integrations/guardrails/patronus-ai.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Patronus AI: Configuration (cont. 2).

## Configuration (cont. 2)

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 40
>         provider_name: "patronus-ai"
>         policy_name: "patronus-quality-checks"
>         enabled: true
>         timeout: 30
>         config:
>           api_key: "env.PATRONUS_API_KEY"
>           base_url: "https://api.patronus.ai"
>           evaluators:
>             - evaluator: "pii"
>               explain_strategy: "on-fail"
>             - evaluator: "judge"
>               criteria: "patronus:is-concise"
>               explain_strategy: "on-fail"
>           capture: "none"
>
>     rules:
>       - id: 401
>         name: "patronus-openai-output"
>         description: "Run Patronus checks on OpenAI responses"
>         enabled: true
>         cel_expression: "provider == 'openai'"
>         apply_to: "output"
>         sampling_rate: 100
>         timeout: 30
>         provider_config_ids: [40]
> ```

For provider comparison and information on configuring guardrail rules and profiles, see [Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md).
