---
title: "Singulr AI"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/singulr-ai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Singulr AI."
relates_to: ["bifrost-integrations-guardrails-singulr-ai-2"]
---

# Singulr AI

> Source: https://docs.getbifrost.ai/integrations/guardrails/singulr-ai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Singulr AI.

> Use Singulr AI policies with Bifrost Enterprise to block unsafe LLM traffic and apply policy-selected PII redaction.

## Overview

Bifrost Enterprise supports **Singulr AI** as a third-party guardrail provider for LLM requests and responses.

Singulr owns the policies and their decisions. Configure prompt-injection, PII, PHI, or other policies in Singulr, then attach the Singulr profile to a Bifrost rule to choose which traffic is evaluated. Singulr returns an `allow`, `block`, or `redact` decision; Bifrost enforces it inline.

* **Allow:** Bifrost continues the request or response unchanged.
* **Block:** Bifrost returns a guardrail intervention and does not continue that phase.
* **Redact:** Singulr returns entity spans. Bifrost validates those spans, replaces the matching runtime text, and persists the redacted values in Bifrost logs.

<Note>
  Singulr selects whether a policy allows, blocks, or redacts. The Singulr profile does not expose a separate Bifrost `action`, `redaction_strategy`, or `redaction_mode` setting. Its redaction behavior is fixed to runtime replacement after Bifrost validates the spans returned by Singulr.
</Note>

<Note>
  **Streaming output:** For `output` and `both` rules, Bifrost holds the response until generation is complete, evaluates the complete response with Singulr once, then releases the allowed/redacted response or returns a guardrail intervention. It does not send individual stream chunks to Singulr.
</Note>

## Prerequisites

* Bifrost Enterprise with guardrails enabled
* A Singulr API key
* A Singulr Application ID and Guardrail ID for the application/policy you want to enforce
* Required policies enabled in Singulr for the selected guardrail
* Network egress from Bifrost to the Singulr API over HTTPS

## Set Up Policies in Singulr

Before creating the Bifrost profile:

1. Create or select the Singulr application that represents the workload you want to protect.
2. Create or select its guardrail configuration.
3. Enable the required Singulr policies, such as prompt injection, PII, or PHI.
4. Configure each policy's decision in Singulr: allow, block, or redact.
5. Copy the API key, complete Application ID, and Guardrail ID into Bifrost.

<Tip>
  The Application ID is the complete bracketed value supplied by Singulr. Keep separate Singulr applications and guardrail IDs for environments that need independent policy changes.
</Tip>

## How It Works

1. Create a Bifrost provider configuration with `provider_name: "singulr-ai"`.
2. Attach it to a guardrail rule that applies to `input`, `output`, or `both`.
3. Bifrost sends the selected conversation to Singulr before the LLM call, or sends the completed assistant response after the call.
4. Singulr evaluates the applicable policies and returns `allow`, `block`, or `redact`.
5. Bifrost maps that decision to the request or response path.

For an output evaluation, Bifrost sends prior conversation context in `messages` and the final assistant output in a separate `response` object. Singulr uses the context for evaluation, but Bifrost only permits redaction of the final assistant response.

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| `api_key` | string | Yes | - | Singulr API key. Supports `env.SINGULR_API_KEY`. |
| `application_id` | string | Yes | - | Complete Application ID supplied by Singulr. |
| `guardrail_id` | string | Yes | - | Guardrail configuration ID supplied by Singulr. |
| `base_url` | string | No | `https://dev-app6.ai-platform.singulr.ai` | Singulr API root. Bifrost appends `/api/v1/ai-gateway/bifrost`. Supports `env.SINGULR_BASE_URL`. |
| `timeout` | integer | No | `30` | Provider execution timeout in seconds. |
