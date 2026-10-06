---
title: "Check Point's AI Agent Security"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Check Point's AI Agent Security."
relates_to: ["bifrost-integrations-guardrails-checkpoint-2"]
---

# Check Point's AI Agent Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Check Point's AI Agent Security.

> Integrate Check Point's AI Agent Security with Bifrost to screen prompts and responses, enforce Check Point policies, and redact supported findings.

## Overview

Bifrost Enterprise supports [**Check Point's AI Agent Security**](https://www.checkpoint.com/ai-security/ai-agent-security/) as a third-party guardrail provider for screening LLM conversations.

Check Point owns the project policy and detector decision. Bifrost owns when the policy runs and what happens next: it can block the interaction, record the detection without intervening, or redact supported matches before content continues through the gateway.

Bifrost calls Check Point's `POST /v2/guard` endpoint with an OpenAI Chat Completions-style `messages` array. Chat Completions already use this shape; Bifrost normalizes Responses API and ordinary Anthropic Messages text into the same message format before screening.

<Note>
  **Streaming output:** For `output` and `both` rules, Bifrost holds the response until the stream is complete, screens the complete output once, and then blocks, redacts, or releases it. Check Point does not inspect individual response chunks in this integration.
</Note>

## Prerequisites

* Bifrost Enterprise with guardrails enabled
* A Check Point API key
* A Check Point project with a policy assigned to it
* Bifrost must be able to connect to the Check Point API over HTTPS. If your deployment restricts outbound connections, allow the configured Check Point API host.

## Set Up Check Point's AI Agent Security

1. Sign in to the [Check Point AI Guardrails Dashboard](https://platform.lakera.ai/).
2. Open **Policies** and create or select the policy you want Bifrost to enforce.
3. Configure the policy's detectors and sensitivity.
4. Open **Projects**, create or select a project, and assign the policy to it.
5. Copy the project ID. Bifrost sends this value as `project_id` on every screening request.
6. Open **API Access** and create an API key for Bifrost.

<Frame>
  <img src="https://mintcdn.com/bifrost/8pv_FVNILRxSx_YF/media/guardrails/lakera-policy-setup.png?fit=max&auto=format&n=8pv_FVNILRxSx_YF&q=85&s=71de12760eaf99cf5edf3675bb23290f" alt="Check Point policies page showing policies, detector coverage, sensitivity, and assigned projects" width="3814" height="1712" data-path="media/guardrails/lakera-policy-setup.png" />
</Frame>

<Tip>
  Use a separate Check Point project for each application and environment. The project selects the assigned policy, so sharing one project can unintentionally couple policy changes across workloads.
</Tip>

Check Point's default policy is intentionally strict. Review its enabled detectors and sensitivity before attaching it to production traffic.
