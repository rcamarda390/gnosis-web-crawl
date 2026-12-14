---
title: "Overview: Profile Execution Order"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Profile Execution Order."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-8.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-10.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Profile Execution Order.

## Profile Execution Order

When a rule links more than one profile, the rule editor shows an Execution order list under the profile picker. Profiles run top to bottom whenever the rule matches. Drag a profile by its handle to change its position.

Guardrail rule editor with four linked profiles in a draggable Execution order list and the Chain profiles switch turned on

| Outcome of a profile | Effect on the remaining profiles |
| - | - |
| Allows the content | The next profile runs |
| Blocks the content | Later profiles do not run and the rule returns the intervention |
| Provider error or timeout | Fails open: the error is reported and the next profile still runs. With Block when guardrail is unavailable on, a failed profile that can block or redact stops the rule: later profiles do not run and the rule blocks. See Provider Failures |

Put a cheap, local profile such as [Custom Regex](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex.md) first to block obvious cases before an external provider is called. The order is saved with the rule. Through the API, list profiles in the order you want them to run in selectedGuardrailProfiles; duplicates are rejected.

By default, every profile evaluates the original payload, so a value an earlier profile redacts still reaches the profiles after it. To prevent that, chain the profiles.

#### Chained Profile Execution

When a rule has more than one enabled profile, turn on Chain profiles in the rule editor. Through the API, set "profileExecutionMode": "chained"; in config.json, set "profile_execution_mode": "chained". Profiles then run in execution order, and each one evaluates the payload as the profiles above it redacted or transformed it. A local redactor such as Custom Regex or [Secrets Detection](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md) can run first, so external and judge profiles later in the chain never see the values it caught.

## Profile Execution Order (cont. 1)

* Later profiles see every earlier finding replaced, including logs_only findings, so the chain never forwards a value it already flagged.
* A block stops the chain. A profile that errors or times out is skipped, and the next profile sees the payload as it stood.
* Chaining applies within a rule; separate rules still run in parallel. A rule with one profile never chains.
* It covers LLM input and output, streaming output, and MCP tool arguments and results.
* If a profile's rewrite cannot be combined safely with the earlier ones, the rule fails closed with an error.

Chaining is off by default (independent), so existing rules keep their behavior.

## Excluding the System Prompt

Turn on Exclude system prompt on an LLM rule (exclude_system_prompt: true in config files, excludeSystemPrompt: true through the API) to keep system messages away from the rule's providers. This covers system messages in Chat Completions, instructions in the Responses API, and system in the Anthropic Messages API, wherever they sit in the conversation. The rule's providers neither check these messages nor receive them as conversation context, including the conversation some providers receive alongside an output check.

Use it when a long system prompt adds cost or latency to every check, or when its instructions trigger false positives. Keep in mind:

* Providers that use the system prompt as context, such as prompt-injection detectors, may become less accurate.
* The conversation history window (max_turns_to_send) counts only the turns the rule sends.
* When a request holds nothing but system messages, the rule skips that request. It does not block, even with Block when guardrail is unavailable on.

The option is off by default, so existing rules keep their behavior.

## Managing Profiles

Profiles are reusable configurations for guardrail providers. External providers include credentials, endpoints, and detection thresholds. Custom Regex and Secrets Detection run locally. Prompt Guardrails uses a configured Bifrost LLM provider and model as its judge.

Guardrail Providers page listing every supported provider with the Presidio configurations table
