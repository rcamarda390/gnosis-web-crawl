---
title: "Check Point's AI Agent Security"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Check Point's AI Agent Security."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint-2.md
---

# Check Point's AI Agent Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Check Point's AI Agent Security.

> Integrate Check Point's AI Agent Security with Bifrost to screen prompts and responses, enforce Check Point policies, and redact supported findings.

## Overview

Bifrost Enterprise supports [Check Point's AI Agent Security](https://www.checkpoint.com/ai-security/ai-agent-security/) as a third-party guardrail provider for screening LLM conversations.

Check Point owns the project policy and detector decision. Bifrost owns when the policy runs and what happens next: it can block the interaction, record the detection without intervening, or redact supported matches before content continues through the gateway.

Bifrost calls Check Point's POST /v2/guard endpoint with an OpenAI Chat Completions-style messages array. Chat Completions already use this shape; Bifrost normalizes Responses API and ordinary Anthropic Messages text into the same message format before screening.

> [!NOTE]
>
> Streaming output: For output and both rules, Bifrost holds the response until the stream is complete, screens the complete output once, and then blocks, redacts, or releases it. Check Point does not inspect individual response chunks in this integration.

## Prerequisites

* Bifrost Enterprise with guardrails enabled
* A Check Point API key
* A Check Point project with a policy assigned to it
* Bifrost must be able to connect to the Check Point API over HTTPS. If your deployment restricts outbound connections, allow the configured Check Point API host.

## Set Up Check Point's AI Agent Security

1. Sign in to the [Check Point AI Guardrails Dashboard](https://platform.lakera.ai/).
2. Open Policies and create or select the policy you want Bifrost to enforce.
3. Configure the policy's detectors and sensitivity.
4. Open Projects, create or select a project, and assign the policy to it.
5. Copy the project ID. Bifrost sends this value as project_id on every screening request.
6. Open API Access and create an API key for Bifrost.

Check Point policies page showing policies, detector coverage, sensitivity, and assigned projects

> [!TIP]
>
> Use a separate Check Point project for each application and environment. The project selects the assigned policy, so sharing one project can unintentionally couple policy changes across workloads.

Check Point's default policy is intentionally strict. Review its enabled detectors and sensitivity before attaching it to production traffic.

## How It Works

1. Create a provider configuration for Check Point's AI Agent Security in Bifrost.
2. Attach the configuration to a guardrail rule.
3. Set the rule to run on input, output, or both.
4. When the rule matches, Bifrost converts the retained conversation into Check Point's OpenAI-style messages format.
5. Bifrost sends the messages, Check Point project ID, breakdown request, and Bifrost request metadata to POST /v2/guard.
6. Check Point evaluates the latest interaction using the earlier messages as context and returns a flagged decision.
7. Bifrost applies the provider's configured action.
8. Bifrost records detector summaries and Check Point's request UUID in guardrail diagnostics when available.

When action is redact, Bifrost also sends payload: true so Check Point can return supported finding locations:

```json theme={null}
{
  "messages": [
    {
      "role": "system",
      "content": "You are a support assistant."
    },
    {
      "role": "user",
      "content": "Email me at alex@example.com"
    }
  ],
  "project_id": "project-1234567890",
  "payload": true,
  "breakdown": true,
  "metadata": {
    "bifrost_source": "input",
    "bifrost_provider": "openai",
    "bifrost_model": "gpt-5.4"
  }
}
```

Both runtime screening and Verify use POST /v2/guard. Verification checks that Bifrost can make a normal screening request with the configured credentials and project, so it can appear in Check Point request logs. There is no separate no-event health-check call.
