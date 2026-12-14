---
title: "Dash Security"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/dash-security.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Dash Security."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-dash-security-2.md
---

# Dash Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/dash-security.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Dash Security.

> Use Dash Security interaction policies with Bifrost Enterprise to monitor or block LLM prompts, responses, and MCP tool calls, and to redact prompt and response text.

## Overview

Bifrost Enterprise supports Dash Security as a third-party guardrail provider for LLM prompts, model responses, and MCP tool calls.

Dash owns the policy. You set up detectors, scope, and response actions in Interactions policies in the Dash console, and they apply to traffic from your Bifrost integration. Attach a Dash profile to a Bifrost rule to choose which traffic Dash checks. Bifrost then enforces Dash's decision inline.

| Dash outcome | Bifrost behavior |
| - | - |
| No match or Monitor | The request or response continues unchanged. Monitor policies raise runtime alerts in Dash. |
| Redact data | Bifrost replaces the prompt or response text with the masked text Dash returns, for example `john****.com`. |
| Block interaction | Bifrost rejects the request, or replaces the response, with a guardrail intervention that carries Dash's block message. |

Notify and Task actions send alerts to your channels and create tickets from Dash. They don't change the request.

> [!NOTE]
>
> If Bifrost can't map Dash's masked text back onto the content it sent, it blocks the request instead of forwarding the original content.

## Prerequisites

* Bifrost Enterprise with guardrails enabled
* A Dash Security account with access to Integrations and Governance Policies
* Network egress from Bifrost to your Dash base URL over HTTPS

## Set Up Dash

### Create the Bifrost Integration

1. In the Dash console, open Integrations in the left navigation, then AI Gateways.
2. Select Bifrost and create an integration.
3. Copy the integration's base URL and API key into Bifrost. The base URL ends in the integration ID, for example https://ddc.dashruntime.com/api/v1/bifrost/<integration_id>.

### Create an Interactions Policy

1. Open Governance Policies and create an Interactions policy.
2. Under General, name and describe the policy.
3. Under When, choose the Trigger stages the policy runs on and add the Detectors it looks for, such as PII, exposed credentials, or prompt injection.
4. Under Scope, choose the Users and Platforms the policy applies to. All Platforms includes your Bifrost integration.
5. Under Then, keep Monitor to raise runtime alerts, or choose an Enforce action. Each action lists the platforms it's available on. Bifrost is listed under AI Gateways, which support Redact data and Block interaction. You can also add Notify and Task actions.
6. Save and enable the policy.

> [!TIP]
>
> Create one policy per scenario, such as redacting PII in prompts or blocking leaked credentials, so you can enable, tune, and review each one on its own.

## How It Works

1. Create a Bifrost provider configuration with provider_name: "dash-security".
2. Attach it to a guardrail rule that applies to input, output, or both, or to an MCP rule.
3. Bifrost sends Dash a check at each stage the rule covers:
   * Prompt: before the model call, Bifrost sends the conversation within the rule's history setting, including tool calls, tool results, and the tools the request declares.
   * Response: after the model call, Bifrost sends the completed response text and its tool calls.
   * MCP tool call: before an MCP tool runs, Bifrost sends the tool name, its MCP server, and its arguments.
4. Dash evaluates its enabled policies and returns a decision. Bifrost applies it to the matching prompt, response, or tool call.

When Dash blocks, Bifrost returns HTTP 400 with type: "guardrail_intervention" and Dash's block message, for example The following interaction was blocked by your Organization Policy. An input rule stops the request before it reaches the model. A blocked stream ends with the same error.

## Streaming Responses

For streaming requests, an output rule with Dash holds the response until generation completes. Dash checks the complete response once. Bifrost then releases the allowed or redacted response, or ends the stream with the guardrail intervention. See [Streaming Output Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md).
