---
title: "CrowdStrike AIDR"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use CrowdStrike AIDR."
relates_to: ["bifrost-integrations-guardrails-crowdstrike-aidr-2"]
---

# CrowdStrike AIDR

> Source: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CrowdStrike AIDR.

> Integrate CrowdStrike AI Detection and Response with Bifrost Enterprise to inspect LLM inputs and outputs, block policy violations, redact sensitive content, and send AI security telemetry to AIDR.

## Overview

Bifrost Enterprise supports **CrowdStrike AI Detection and Response (AIDR)** as a third-party guardrail provider for LLM request and response traffic.

Use it when your organization already manages AI security policies in CrowdStrike and you want Bifrost to enforce those policies inline before prompts reach an LLM and before model responses reach users.

CrowdStrike owns the detection policy. Bifrost owns the gateway enforcement path: it selects when to call AIDR, sends the relevant AI traffic, then blocks or rewrites the Bifrost request/response based on AIDR's verdict.

<Note>
  **Streaming output:** When this profile is used in an `output` or `both` rule, Bifrost accumulates the stream until the model response is complete, then checks the full response. It does not check individual stream chunks. See [Streaming Output Guardrails](/enterprise/guardrails#streaming-output-guardrails) for details.
</Note>

## When To Use It

CrowdStrike AIDR is useful for:

* Detecting and blocking prompt injection or jailbreak attempts
* Preventing sensitive data, credentials, PII, or custom entities from being sent to an LLM
* Redacting or defanging content when your AIDR policy returns transformed text
* Evaluating both input prompts and output completions with different AIDR policy rules
* Sending AI security findings and metadata into the CrowdStrike AIDR console
* Inspecting tool definitions, assistant tool calls, and tool results in chat-based agent flows

<Note>
  Bifrost follows the AIDR policy response. Detector findings alone do not block traffic unless AIDR returns `blocked: true`. If you want Bifrost to stop a request, configure the relevant AIDR policy rule action to block.
</Note>

## Prerequisites

* Bifrost Enterprise with the guardrails plugin enabled
* A CrowdStrike Falcon tenant in a supported AIDR cloud: US-1, US-2, or EU-1
* An AIDR subscription: **AIDR for Workforce** or **AIDR for Agents**. For Bifrost gateway/application traffic, **AIDR for Agents** is the relevant subscription.
* A Falcon user with permission to manage AIDR collectors, typically the AIDR Admin role
* A CrowdStrike AIDR collector assigned to the policy you want Bifrost to enforce
* Network egress from Bifrost to the configured AIDR API URL over HTTPS

For CrowdStrike-side subscription, role, supported cloud, policy, and collector details, see the [CrowdStrike AIDR overview](https://aidr-docs.crowdstrike.com/docs/aidr/).

## Set Up The AIDR Collector

Before configuring Bifrost, create or open the CrowdStrike AIDR collector that Bifrost will use:

1. In the Falcon console, open the menu and go to **AI Detection and Response** > **Collectors**.
2. Create an **Application** collector for Bifrost, or open an existing collector your security team already created.
3. Configure the collector name, logging mode, and policy.
   * Assign a policy if you want AIDR to block or redact traffic.
   * If no policy is assigned, AIDR can still provide visibility, but Bifrost will not receive policy block/redaction decisions to enforce.
4. Save the collector.
5. Open the collector's **Config** tab.
6. Copy the **API token** into Bifrost as `api_key`.
7. Copy the **Base URL** into Bifrost as `base_url`.

For US-1, the base URL is usually `https://api.crowdstrike.com/aidr/aiguard`. For US-2 or EU-1 tenants, use the regional base URL shown in the collector configuration.
