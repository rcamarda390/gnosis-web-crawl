---
title: "Overview: Profile Execution Order"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Profile Execution Order."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-8.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-10.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Profile Execution Order.

## Profile Execution Order

When a rule links more than one profile, the rule editor shows an Execution order list under the profile picker. Profiles run top to bottom whenever the rule matches. Drag a profile by its handle to change its position.

Guardrail rule editor with four linked profiles in a draggable Execution order list and the Chain profiles switch turned on

| Outcome of a profile | Effect on the remaining profiles |
| - | - |
| Allows the content | The next profile runs |
| Blocks the content | Later profiles do not run and the rule returns the intervention |
| Provider error or timeout | Fails open: the error is reported and the next profile still runs |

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

## Managing Profiles

Profiles are reusable configurations for guardrail providers. External providers include credentials, endpoints, and detection thresholds. Custom Regex and Secrets Detection run locally. Prompt Guardrails uses a configured Bifrost LLM provider and model as its judge.

Guardrail Providers page listing every supported provider with the Presidio configurations table

## Profile Properties

| Property | Type | Required | Description |
| - | - | - | - |
| id | integer | Yes | Unique identifier for the profile |
| provider_name | string | Yes | Provider type: regex, secrets, prompt-guardrail, presidio, azure-pii, bedrock, azure, model-armor, crowdstrike-aidr, grayswan, patronus-ai, lakera, repelloai-argus, singulr-ai, noma-security, or a10 |
| policy_name | string | Yes | Descriptive name for the policy |
| enabled | boolean | Yes | Whether the profile is active |
| config | object | No | Provider-specific configuration |
