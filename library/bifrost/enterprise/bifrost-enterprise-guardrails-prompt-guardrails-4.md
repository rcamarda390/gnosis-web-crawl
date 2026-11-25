---
title: "Prompt Guardrails: Configuration (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prompt Guardrails: Configuration (cont. 2)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails-5.md
---

# Prompt Guardrails

> Source: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prompt Guardrails: Configuration (cont. 2).

## Configuration (cont. 2)

> Updates keep config keys the request omits. When you switch an existing profile between judge types, send the other type's settings as empty values ("prompt_template": "" and "max_output_tokens": 0, or "block_threshold": 0). A profile that still stores them loads and ignores them, but the stored config no longer matches what runs.
>
> The management API assigns the profile ID after creation. Attach the profile to a rule as "prompt-guardrail:<id>"; see [Creating Rules](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md).

> [tab] config.json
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

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 3
>         provider_name: "prompt-guardrail"
>         policy_name: "block-medical-diagnoses"
>         enabled: true
>         timeout: 30
>         config:
>           judge_provider: "openai"
>           judge_model: "gpt-4o-mini"
>           rule: "Block responses that provide a definitive medical diagnosis for an individual."
>           max_output_tokens: 1000
> ```

## Configuration Fields

| Field | Required | Default | Description |
| - | - | - | - |
| judge_type | No | llm | llm or decision. See Decision Model Judges. |
| judge_provider | Yes | - | Configured Bifrost provider used for the internal judge request. |
| judge_model | Yes | - | llm: a Chat Completions or Responses model. decision: a native decision model. |
| rule | Yes | - | Natural-language policy the judge evaluates. |
| prompt_template | No | Built-in classifier prompt | llm only. Judge system-prompt template. It must contain {{rule}} and must not contain {{content}}. |
| timeout | No | 30 | Judge-request timeout in seconds. Must be greater than zero. |
| max_output_tokens | No | 1000 | llm only. Maximum judge response tokens, including any reasoning tokens. Must be between 1 and 1024. |
| block_threshold | No | 0.9 | decision only. Blocks when the violation probability is at or above this value. Must be greater than 0 and at most 1. |

The default system prompt treats the configured rule as the complete policy. It blocks only clear rule violations and allows unrelated, ambiguous, or uncertain content. If you customize the prompt, preserve {{rule}}; Bifrost always sends the evaluated content separately and appends the required JSON output format to every system prompt, so a custom template does not need to describe the response shape.

## Prompt Policy vs. Guardrail Rule

Prompt Guardrails uses two different kinds of rules:

| Rule | Purpose | Example |
| - | - | - |
| Prompt Guardrail policy | Describes what the judge should block | Block responses that provide a definitive medical diagnosis. |
| Guardrail CEL rule | Selects which traffic runs the profile and on which phase | provider == "openai" && team == "support" |

The guardrail rule also owns input, output, or both, sampling, execution timeout, maximum turns, streaming replay settings, and the linked profile IDs.

Guardrail rule editor showing target, input and output phases, linked profiles, sampling, and timeout
