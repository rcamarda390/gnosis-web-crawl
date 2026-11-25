---
title: "Prompt Guardrails: Configuration"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prompt Guardrails: Configuration."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails-4.md
---

# Prompt Guardrails

> Source: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prompt Guardrails: Configuration.

## Configuration

> [tab] Web UI
>
> Prompt Guardrail Configuration panel with judge provider, judge model, and natural-language rule fields
>
> 1. Go to Guardrails > Providers.
>
> 2. Select Prompt Guardrails.
>
> 3. Click Add Configuration.
>
> 4. Enter a descriptive Name.
>
> 5. Choose the Judge Type: LLM or Decision Model.
>
> 6. Select the Judge Provider and Judge Model. With Decision Model, only providers that serve decision models are listed.
>
> 7. Enter the natural-language policy in Rule.
>
> 8. For a decision model, set the Block Threshold.
>
> 9. Optionally expand Additional Configuration to change the timeout and, for an LLM judge, the system prompt or output-token limit.
>
> 10. Turn on Enabled if the profile should run as soon as it is attached.
>
> 11. Click Verify and Save. Bifrost runs a live judge request first and saves the profile only if it passes.
>
> 12. Go to Guardrails > Configuration and attach the profile to a guardrail rule.
>
> > [!NOTE]
> >
> > When you edit an existing profile, Re-verify runs the live check without saving, and Verify and Save saves your changes after they pass verification. A change you already checked with Re-verify is saved without a second check. Each judge type keeps its own provider and model, so switching the judge type and back restores them.

## Configuration (cont. 1)

> [tab] API
>
> Create a Prompt Guardrails profile:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/prompt-guardrail \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "block-medical-diagnoses",
>     "enabled": true,
>     "config": {
>       "judge_provider": "openai",
>       "judge_model": "gpt-4o-mini",
>       "rule": "Block responses that provide a definitive medical diagnosis for an individual.",
>       "timeout": 30,
>       "max_output_tokens": 1000
>     }
>   }'
> ```
>
> Verify the configuration before saving it:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/prompt-guardrail/verify \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "block-medical-diagnoses",
>     "config": {
>       "judge_provider": "openai",
>       "judge_model": "gpt-4o-mini",
>       "rule": "Block responses that provide a definitive medical diagnosis for an individual.",
>       "timeout": 30,
>       "max_output_tokens": 1000
>     }
>   }'
> ```
>
> To judge with a decision model, set judge_type and block_threshold and omit prompt_template and max_output_tokens:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/prompt-guardrail \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "block-medical-diagnoses-dm",
>     "enabled": true,
>     "config": {
>       "judge_type": "decision",
>       "judge_provider": "typesafe",
>       "judge_model": "jev-latest",
>       "rule": "Block responses that provide a definitive medical diagnosis for an individual.",
>       "timeout": 10,
>       "block_threshold": 0.9
>     }
>   }'
> ```
>
