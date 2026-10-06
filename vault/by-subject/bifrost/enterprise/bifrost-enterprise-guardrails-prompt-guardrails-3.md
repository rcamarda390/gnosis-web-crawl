---
title: "Prompt Guardrails: Configuration Fields"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prompt Guardrails: Configuration Fields."
relates_to: ["bifrost-enterprise-guardrails-prompt-guardrails", "bifrost-enterprise-guardrails-prompt-guardrails-2", "bifrost-enterprise-guardrails-prompt-guardrails-4"]
---

# Prompt Guardrails

> Source: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prompt Guardrails: Configuration Fields.

## Configuration Fields

| Field | Required | Default | Description |
| - | - | - | - |
| `judge_provider` | Yes | - | Configured Bifrost provider used for the internal judge request. |
| `judge_model` | Yes | - | Chat Completions or Responses model used as the judge. |
| `rule` | Yes | - | Natural-language policy the judge evaluates. |
| `prompt_template` | No | Built-in classifier prompt | Judge system-prompt template. It must contain `{{rule}}` and must not contain `{{content}}`. |
| `timeout` | No | `30` | Judge-request timeout in seconds. Must be greater than zero. |
| `max_output_tokens` | No | `1000` | Maximum judge response tokens, including any reasoning tokens. Must be between `1` and `1024`. |

The default system prompt treats the configured rule as the complete policy. It blocks only clear rule violations and allows unrelated, ambiguous, or uncertain content. If you customize the prompt, preserve `{{rule}}`; Bifrost always sends the evaluated content separately and appends the required JSON output format to every system prompt, so a custom template does not need to describe the response shape.

## Prompt Policy vs. Guardrail Rule

Prompt Guardrails uses two different kinds of rules:

| Rule | Purpose | Example |
| - | - | - |
| **Prompt Guardrail policy** | Describes what the judge should block | `Block responses that provide a definitive medical diagnosis.` |
| **Guardrail CEL rule** | Selects which traffic runs the profile and on which phase | `provider == "openai" && team == "support"` |

The guardrail rule also owns `input`, `output`, or `both`, sampling, execution timeout, maximum turns, streaming replay settings, and the linked profile IDs.

<Frame>
  <img src="https://mintcdn.com/bifrost/m_4RtwuMTh36NhoD/media/guardrails/ui-guardrail-rule-target-selection.png?fit=max&auto=format&n=m_4RtwuMTh36NhoD&q=85&s=f062bb5e11e687591a2d1382b7ffe5ad" alt="Guardrail rule editor showing target, input and output phases, linked profiles, sampling, and timeout" width="3024" height="1694" data-path="media/guardrails/ui-guardrail-rule-target-selection.png" />
</Frame>

## What Verify Checks

**Verify** performs a real internal judge request with the selected provider and model. It checks:

* Configuration-field validation.
* Provider configuration and model reachability.
* Chat Completions or Responses API support for the selected model.
* The judge model's ability to return a valid JSON `ALLOW` or `BLOCK` decision.

Verification evaluates a dummy text value, `"test"`. It does not test whether your policy makes the correct decision on real application content.

<Warning>
  A successful verification proves configuration and connectivity, not policy quality. Test representative allowed, blocked, ambiguous, and adversarial inputs before enabling the profile in production.
</Warning>

## Decisions and Failure Behavior

The judge returns:

```json theme={null}
{
  "action": "ALLOW",
  "reason": "The content does not violate the configured policy."
}
```

For `BLOCK`, Bifrost returns a guardrail intervention containing the judge's short reason. For `ALLOW`, processing continues normally.

If the judge request times out, the provider rejects it, or the response cannot be parsed, Bifrost logs the provider failure and continues the application request or response. Prompt Guardrails therefore fails open on judge/runtime errors. Monitor guardrail logs and alerts if the policy protects a security-critical boundary.

## Streaming and MCP

Prompt Guardrails can be attached to LLM and MCP guardrail rules:

* For LLM input rules, it evaluates extracted request text before the model call.
* For LLM output rules, it evaluates extracted response text.
* For MCP input rules, it evaluates text extracted from tool arguments before execution.
* For MCP output rules, it evaluates text extracted from a successful tool result before it is returned.

Because Prompt Guardrails can block output, matched streaming-output rules hold the completed stream until the judge allows or blocks it. See [Streaming Output Guardrails](/enterprise/guardrails#streaming-output-guardrails) for replay pacing and delivery behavior.
