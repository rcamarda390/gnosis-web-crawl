---
title: "Prompt Guardrails: Judge Model Requirements"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prompt Guardrails: Judge Model Requirements."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails-3.md
---

# Prompt Guardrails

> Source: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prompt Guardrails: Judge Model Requirements.

## Judge Model Requirements

The selected judge provider must already be configured and enabled in Bifrost. An LLM judge model must support Chat Completions or the Responses API; a decision model judge has its own requirements, covered in Decision Model Judges. For an LLM judge, Bifrost prefers Chat Completions and switches to the Responses API when the provider requires it.

An LLM judge request sends only the system prompt, the evaluated content, and the output-token limit. It does not send response_format or sampling parameters such as temperature, so models without structured-output support, including self-hosted models, can be used as judges. The system prompt instructs the judge to return the JSON decision, and Bifrost validates the reply strictly.

Model-catalog metadata is not required. When the catalog describes the selected model, the UI shows its advertised capabilities as hints, but Verify is the authoritative check because it calls the model.

> [!NOTE]
>
> Reasoning models spend output tokens on reasoning before they write the decision. If verification reports that the judge returned no text decision, increase max_output_tokens.

## Decision Model Judges

Set judge_type to decision to judge with a [decision model](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) instead of an LLM. Decision models answer a typed question with a calibrated probability rather than generated text, so they are typically faster and cheaper per evaluation than an LLM judge, and the blocking point is a number you tune instead of a prompt you rewrite.

For each evaluation, Bifrost sends one predicate question on the /v1/decisions path: its instructions ask whether the text violates the policy, and its criteria define true as a violation and false as text that is unrelated to the policy or only breaks some other policy. How clear a violation must be is left to block_threshold. The extracted text is the input. Bifrost reads the answer's probability and:

* Blocks when the probability is at or above block_threshold (default 0.9).
* Allows when it is below.

| | LLM judge | Decision model judge |
| - | - | - |
| judge_type | llm (default) | decision |
| Judge models | Chat Completions or Responses models | Native decision models only, such as typesafe/jev-latest, cloudflare/clef-flash, or a [self-hosted](by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md) Laya or Nimble provider |
| Decision | ALLOW or BLOCK with a reason | Violation probability compared with block_threshold |
| Block message | Guardrail intervention: <judge reason> | Guardrail intervention: content matched policy "<profile name>". |
| Tuning | prompt_template, max_output_tokens | block_threshold |

Only native decision models can judge. A chat model returns unsupported_operation, and the compat setting convert_decision_to_responses does not apply to judge requests, so a decision profile never falls back to emulating the decision through a chat model. Use an LLM judge for chat models.

## Decision Model Judges (cont. 1)

Creating or verifying a decision profile with prompt_template or max_output_tokens, or an LLM profile with block_threshold, is rejected. A profile without judge_type is an LLM judge, so existing profiles are unchanged.

A refusal, a missing answer, or an answer without a probability is a judge error. Like every other judge error, it is logged and the guardrail fails open; see Decisions and Failure Behavior.
