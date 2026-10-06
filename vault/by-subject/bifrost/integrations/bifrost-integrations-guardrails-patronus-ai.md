---
title: "Patronus AI"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/patronus-ai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Patronus AI."
relates_to: ["bifrost-integrations-guardrails-patronus-ai-2"]
---

# Patronus AI

> Source: https://docs.getbifrost.ai/integrations/guardrails/patronus-ai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Patronus AI.

> Integrate Patronus AI with Bifrost for LLM security and safety including hallucination detection, PII identification, toxicity screening, and custom evaluators.

## Overview

Bifrost Enterprise supports [**Patronus AI**](https://www.patronus.ai/) as a third-party guardrail provider for evaluating LLM request and response text with Patronus evaluators.

Use it when you want evaluator-based checks such as PII detection, toxicity screening, prompt-injection checks, response quality criteria, or custom evaluators from your Patronus account.

## How It Works

You'll need a Patronus API key to authenticate with their Evaluate API - grab one from the [Patronus dashboard](https://app.patronus.ai/experiments).

1. You create a guardrail provider with `provider_name: "patronus-ai"` and your Patronus API key.
2. You configure one or more Patronus evaluators.
3. You attach that provider to a guardrail rule.
4. The rule decides when to run the provider and whether to evaluate `input`, `output`, or `both`.
5. Bifrost calls the Patronus Evaluate API at `/v1/evaluate`.
6. If any evaluator returns `pass: false`, Bifrost returns `GUARDRAIL_INTERVENED`.

The Patronus evaluator flow supported here is text-based: Bifrost sends selected request or response text as the evaluation input.

<Note>
  **Streaming output:** When this profile is used in an `output` or `both` rule, Bifrost accumulates the stream until the model response is complete, then checks the full response. It does not check individual stream chunks. See [Streaming Output Guardrails](/enterprise/guardrails#streaming-output-guardrails) for details.
</Note>

## Capabilities

* **PII Detection**: Identify personally identifiable information using Patronus evaluators
* **Toxicity Screening**: Evaluate text for toxic or unsafe content
* **Prompt Injection Checks**: Use Patronus judge criteria such as `patronus:prompt-injection`
* **Response Quality Checks**: Evaluate outputs for criteria such as conciseness, helpfulness, politeness, JSON validity, code validity, or CSV validity
* **Bias Checks**: Use Patronus criteria for age, gender, and racial bias checks
* **Custom Evaluators**: Use evaluator IDs and criteria configured in your Patronus account

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| `api_key` | string | Yes | - | Patronus API key. Supports `env.PATRONUS_API_KEY`. |
| `base_url` | string | No | `https://api.patronus.ai` | Custom Patronus API base URL. Bifrost appends `/v1/evaluate`. |
| `evaluators` | array | Yes | - | Patronus evaluator entries to run. At least one is required. |
| `capture` | enum | No | `none` | Controls whether Patronus stores evaluation results: `none`, `fails-only`, or `all`. |
| `timeout` | integer | No | `30` | Provider execution timeout in seconds. |

### Evaluator Fields

| Field | Type | Required | Description |
| - | - | - | - |
| `evaluator` | string | Yes | Patronus evaluator name, such as `pii`, `toxicity-perspective-api`, `judge`, or a custom evaluator ID. |
| `criteria` | string | No | Criteria/profile name for evaluators that require one, for example `patronus:is-concise`. |
| `explain_strategy` | enum | No | When to include evaluator explanations: `never`, `on-fail`, `on-success`, or `always`. |

### Capture Modes

Captured evaluation results appear under the **Traces** section in the Patronus dashboard.

| Value | Meaning |
| - | - |
| `none` | Do not capture evaluation results in Patronus. |
| `fails-only` | Capture only failed evaluator results in Patronus. |
| `all` | Capture all evaluator results in Patronus. |

### Explanation Response Modes

| Value | Meaning |
| - | - |
| `never` | Do not request evaluator explanations. |
| `on-fail` | Request explanations for failed evaluator results. |
| `on-success` | Request explanations for passed evaluator results. |
| `always` | Request explanations for all evaluator results. |
