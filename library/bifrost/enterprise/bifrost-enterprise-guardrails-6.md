---
title: "Overview: Rule Properties (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Rule Properties (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-5.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-7.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Rule Properties (cont. 1).

## Rule Properties (cont. 1)

| Property | Type | Required | Description |
| - | - | - | - |
| output_mode | enum | No | enforce (default) acts on output matches; monitor delivers the response untouched and only logs what the output guardrails would do. Requires apply_to output or both. See Monitor Mode |
| input_timing | enum | No | pre_call (default) finishes the input check before the request is sent; parallel runs it alongside the LLM call, holds the response for the verdict, and enforces only blocks. parallel requires target llm and apply_to input or both |
| fail_closed | boolean | No | true blocks traffic when one of the rule's providers errors, times out, or returns an invalid or partial result; false (default) lets it through and logs the failure. See Provider Failures |
| provider_config_ids | array | No | IDs of profiles to use for evaluation, in execution order |
| profile_execution_mode | enum | No | independent (default) gives every linked profile the original payload; chained gives each profile the payload as earlier profiles redacted or transformed it. See Chained Profile Execution |

## Creating Rules

> [tab] Web UI
>
> 1. Navigate to Rules
>    * Go to Guardrails > Configuration
>    * Click Add Rule
>
> Guardrail rules list showing configured rules with status and actions
>
> 2. Configure Rule Settings
>
> Basic Information:
>
> * Name: Enter a descriptive name (e.g., "Block PII in Prompts")
> * Description: Explain the rule's purpose
> * Enabled: Toggle to activate the rule
> * Target: Choose LLM or MCP. LLM is the default for existing rules
>
> Evaluation Settings:
>
> * Apply To: Select when to apply the rule
>   * input - Validate incoming prompts for LLM rules or tool arguments for MCP rules
>   * output - Validate LLM responses or MCP tool results
>   * both - Validate both phases
>
> * CEL Expression: Define the validation logic
>
> * Sampling Rate: Set percentage of requests to evaluate (default: 100%)
>
> * Timeout: Set maximum execution time in seconds (default: 60)
>
> * Block when guardrail is unavailable: Off by default. Blocks traffic when a guardrail provider errors, times out, or returns an invalid or partial result. Applies to profiles that block or redact content before it's sent; detect-only and logs-only profiles never block. See Provider Failures
>
> * Exclude system prompt: Off by default. LLM rules only. Keeps system messages away from the rule's providers. See Excluding the System Prompt
>
> 3. Link Profiles
>    * Select one or more profiles to use for evaluation
>    * Bifrost evaluates linked profiles in the execution order shown under the profile picker. A block stops the remaining profiles for that rule; a provider error fails open and the next profile still runs, unless Block when guardrail is unavailable is on. See Profile Execution Order
>    * With more than one enabled profile, turn on Chain profiles so each profile evaluates the payload as the profiles above it redacted it. See Chained Profile Execution

## Creating Rules (cont. 1)

> 4. Save and Test
>    * Click Save Rule
>    * Use the Test button to validate with sample content
