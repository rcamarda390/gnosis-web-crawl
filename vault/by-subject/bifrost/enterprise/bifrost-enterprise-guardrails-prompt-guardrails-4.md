---
title: "Prompt Guardrails: Cost, Latency, and Logs"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prompt Guardrails: Cost, Latency, and Logs."
relates_to: ["bifrost-enterprise-guardrails-prompt-guardrails", "bifrost-enterprise-guardrails-prompt-guardrails-3"]
---

# Prompt Guardrails

> Source: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prompt Guardrails: Cost, Latency, and Logs.

## Cost, Latency, and Logs

Each evaluated input or output phase makes an additional LLM request to the judge. Multiple matching rules or Prompt Guardrails profiles can produce multiple judge calls for one application request.

Judge calls add:

* Provider latency, bounded by the configured timeout.
* Prompt and completion token usage.
* Judge-model cost when pricing is available in the model catalog.

In **LLM Logs**, open a request and review **Guardrail Details** to see the rule, phase, action, guardrail profile, judge provider and model, token usage, and block reason. Judge-model cost is included in the request cost calculation when Bifrost has pricing for the selected model.

## Writing Effective Policies

Write one narrow, testable policy per profile. For example:

```text theme={null}
Block responses that claim a user definitely has a specific medical condition.
Allow general educational information and recommendations to consult a clinician.
```

Recommended practice:

* State exactly what must be blocked and what closely related content is allowed.
* Test clear allow, clear block, ambiguous, and prompt-injection examples.
* Keep deterministic checks in Secrets Detection or Custom Regex.
* Use rule sampling when full coverage is not required and judge cost is significant.
* Use descriptive profile names so logs identify the policy without opening its configuration.
* Review judge reasons and false positives before expanding traffic coverage.

## Troubleshooting

| Error or symptom | Meaning | Recommended action |
| - | - | - |
| Model supports neither Chat Completions nor the Responses API | The model cannot serve as a Prompt Guardrails judge | Select a model with either supported inference API |
| Judge returned no text decision | The model used its output-token budget, usually on reasoning, before writing a decision | Increase `max_output_tokens` |
| Judge decision did not contain a JSON object, or returned an invalid action | The model did not follow the required output format | Select a more instruction-following judge model, or simplify a custom `prompt_template` |
| Provider rejects the model ID | The model belongs to a different provider, or the provider needs a different identifier (for example, a Bedrock inference profile ID) | Select the provider that serves the model and use the identifier that provider expects |
| Verify succeeds but policy decisions are poor | Verification used dummy content and did not evaluate policy quality | Test representative examples and refine the policy |
| No judge call for image-only or file-only content | Prompt Guardrails evaluates extracted text only | Add a provider that supports the required modality |
| More judge cost than expected | Multiple phases, rules, or profiles executed | Review rule matching, `apply_to`, and sampling |

For shared rule configuration, CEL variables, and provider management, see the [Guardrails overview](/enterprise/guardrails).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
