---
title: "Noma Security"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/noma-security.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Noma Security."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security-2.md
---

# Noma Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/noma-security.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Noma Security.

> Use Noma Security AI-DR runtime protection profiles with Bifrost Enterprise to block, mask, or alert on LLM prompts, responses, and tool activity.

## Overview

Bifrost Enterprise supports Noma Security AI-DR (AI Detection & Response) as a third-party guardrail provider for LLM requests, responses, tool calls, and tool results.

Noma owns the detection policy. Detectors, sensitivity, and the action for each detector are configured in the Runtime Protection profile assigned to a Noma application. Attach the Noma profile to a Bifrost rule to choose which traffic is evaluated; Bifrost enforces Noma's decision inline.

| Noma decision | Bifrost behavior |
| - | - |
| Allow | The request or response continues unchanged. |
| Alert | The content continues unchanged; the detection is recorded in Bifrost guardrail logs and in Noma. |
| Mask | Bifrost replaces each value Noma flagged using the profile's redaction strategy and mode, for example [CREDIT_CARD]. With redaction_mode: logs_only, the request and response stay unchanged and only stored logs are masked. |
| Block or Ask | Bifrost returns a guardrail intervention. ask is treated as a block because a gateway cannot prompt the end user. |

> [!NOTE]
>
> If Bifrost cannot interpret or safely apply a Noma decision, for example an unrecognized decision or a masked value it cannot locate in the content, it fails closed with a guardrail intervention instead of forwarding the original content.

## Prerequisites

* Bifrost Enterprise with guardrails enabled
* A Noma client credential (Client ID and Client Secret) with the Runtime Integrator role, created in Noma under Settings > Client Credentials
* A Runtime Protection profile in Noma for the applications your traffic reports to
* Network egress from Bifrost to your Noma environment over HTTPS

## Set Up Noma

1. Under Settings > Client Credentials, click New Client Credentials and give the credential the Runtime Integrator role.
2. Choose how traffic maps to Noma applications:
   * Leave Application ID empty in Bifrost to report each virtual key as its own application, named after the key. Noma creates the application on the key's first request.
   * Or enter the ID of an application from Runtime Protection > Applications to report all traffic of this configuration to it.
3. Assign a Runtime Protection profile to each application and choose each detector's action: off, alert, mask, or block. Check the profile of any application Noma creates for you.
4. Copy the Client ID and Client Secret, and the Application ID if you use one, into Bifrost.

> [!TIP]
>
> The application selects the profile Noma applies and groups traffic in Noma's Runtime Protection > Sessions view. Reporting by virtual key lets each key carry its own profile.

## How It Works

1. Create a Bifrost provider configuration with provider_name: "noma-security".
2. Attach it to a guardrail rule that applies to input, output, or both.
3. Bifrost sends the conversation to Noma before the LLM call, and the completed assistant response after it. Noma evaluates the latest turn: the newest user message and the tool calls, tool results, and response that follow it.
4. Noma returns a decision for each item, and Bifrost applies it to the matching request, response, tool-call argument, or tool result.

When Noma blocks or asks, Bifrost rejects the request, or ends the stream, with a guardrail_intervention error that carries Noma's evidence, for example Blocked by Noma AI-DR policy: Email detected in the user prompt. Policies your Noma profile runs deferred are evaluated after Noma replies: they appear in Noma but do not block or mask the request.

Each scan carries the application, the Bifrost request ID, and the authenticated user when there is one. The session is the one Bifrost resolves for the request: the x-bf-session-id header, else the client's own session header (for example, Claude Code's x-claude-code-session-id), so related requests are grouped in Noma; otherwise each request is its own session. When client IP capture is enabled (logs_store.capture_client_ip), the caller's IP is sent too.
