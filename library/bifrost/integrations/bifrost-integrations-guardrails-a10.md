---
title: "A10 Guardrails"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/a10.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use A10 Guardrails."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-a10-2.md
---

# A10 Guardrails

> Source: https://docs.getbifrost.ai/integrations/guardrails/a10.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use A10 Guardrails.

> Use an A10 Guardrails firewall with Bifrost Enterprise to block or rewrite LLM requests and responses according to A10 policies.

## Overview

Bifrost Enterprise supports A10 Guardrails as a third-party guardrail provider for LLM requests and responses.

A10 owns the policies and their decisions. Configure the rules on your A10 Guardrails firewall, then attach the A10 profile to a Bifrost rule to choose which traffic is evaluated. Bifrost sends the selected text to the firewall and enforces the result inline:

* Allow: Bifrost continues the request or response unchanged. A10 FLAG results are recorded but do not block.
* Block: Bifrost returns a guardrail intervention and does not continue that phase.
* Rewrite: A10 returns transformed text, for example after redacting a value. Bifrost replaces the matching request or response text with A10's version.

> [!NOTE]
>
> A10 is a provider-managed transformation: the firewall returns already-rewritten text, and Bifrost applies it. The A10 profile does not expose Bifrost action, redaction_strategy, or redaction_mode settings. See [Bifrost-Managed vs Provider-Managed Rewrites](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).

## Prerequisites

* Bifrost Enterprise with guardrails enabled
* A reachable A10 Guardrails firewall deployment and its base URL
* An A10 client ID for that firewall
* Input and/or output guardrails configured on the firewall
* Network egress from Bifrost to the firewall

## How It Works

1. Create a Bifrost provider configuration with provider_name: "a10".
2. Attach it to a guardrail rule that applies to input, output, or both.
3. Bifrost sends a POST request to <base_url>/v1/validateParsedText with the client ID in the x-eag-clientid header. Bifrost also sets direction headers so the firewall applies its input or output guardrails.
4. A10 evaluates its rules and returns an overall action, per-rule results, and any transformed text.
5. Bifrost maps that result to the request or response path.

Input evaluation sends an OpenAI-compatible chat request with the routed model name. Each text segment is sent as its own message so that A10's transformed messages stay aligned with the original positions. Roles other than system, developer, user, assistant, and tool are sent as user.

Output evaluation sends an OpenAI-compatible chat.completion object, with each response text segment as a separate assistant choice.

### Decision Mapping

| A10 result | Bifrost behavior |
| - | - |
| Overall Action is BLOCK/BLOCKED, or any rule result is blocked | Guardrail intervention |
| FLAG or no action | Content continues unchanged |
| Transformed text returned (FinalInputJson, ConsolidatedFinalInput, or ConsolidatedFinalOutput) | Bifrost applies the rewritten text |
| A10 reports a redaction or transform (REDACT, REDACTED, TRANSFORMED, or a redacted rule), but Bifrost cannot apply it exactly | Guardrail intervention (fails closed) |

Bifrost records up to eight A10 rule names and actions with the guardrail result. Screened content is not included in that summary.

> [!WARNING]
>
> If A10 reports a redaction but the transformed messages cannot be mapped back to the original text, for example because the message count differs, Bifrost blocks instead of forwarding the original content.

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| base_url | string | Yes | - | Firewall origin, such as https://firewall.example.com. Must be an absolute http or https URL with no path, query, fragment, or credentials. A trailing slash is accepted. Bifrost appends /v1/validateParsedText. |
| client_id | string | Yes | - | A10 client ID sent as x-eag-clientid. Supports env.A10_CLIENT_ID. Stored encrypted and redacted in API responses. |
| timeout | integer | No | 30 | Provider execution timeout in seconds. A nearer request deadline takes precedence. |
