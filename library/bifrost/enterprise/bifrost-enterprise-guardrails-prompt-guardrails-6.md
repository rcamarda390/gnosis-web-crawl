---
title: "Prompt Guardrails: Troubleshooting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prompt Guardrails: Troubleshooting."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails-5.md
---

# Prompt Guardrails

> Source: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prompt Guardrails: Troubleshooting.

## Troubleshooting

| Error or symptom | Meaning | Recommended action |
| - | - | - |
| Model supports neither Chat Completions nor the Responses API | The model cannot serve as an LLM judge | Select a model with either supported inference API, or use a decision model judge if it is a native decision model |
| Judge returned no text decision | The model used its output-token budget, usually on reasoning, before writing a decision | Increase max_output_tokens |
| Judge decision did not contain a JSON object, or returned an invalid action | The model did not follow the required output format | Select a more instruction-following judge model, or simplify a custom prompt_template |
| Provider rejects the model ID | The model belongs to a different provider, or the provider needs a different identifier (for example, a Bedrock inference profile ID) | Select the provider that serves the model and use the identifier that provider expects |
| Verify succeeds but policy decisions are poor | Verification used dummy content and did not evaluate policy quality | Test representative examples and refine the policy |
| No judge call for image-only or file-only content | Prompt Guardrails evaluates extracted text only | Add a provider that supports the required modality |
| Decision judge fails with unsupported_operation | The selected model is a chat model, not a native decision model | Select a decision model, or switch the profile to an LLM judge |
| Decision judge blocks too much or too little | The threshold does not match the policy's risk tolerance | Raise block_threshold to block only clear violations, or lower it to block borderline content |
| More judge cost than expected | Multiple phases, rules, or profiles executed | Review rule matching, apply_to, and sampling |

For shared rule configuration, CEL variables, and provider management, see the [Guardrails overview](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md).
