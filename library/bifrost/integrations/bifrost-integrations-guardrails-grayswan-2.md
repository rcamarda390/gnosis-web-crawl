---
title: "Gray Swan Cygnal: Streaming Output and Tool Calls"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/grayswan.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Gray Swan Cygnal: Streaming Output and Tool Calls."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-grayswan.md
---

# Gray Swan Cygnal

> Source: https://docs.getbifrost.ai/integrations/guardrails/grayswan.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Gray Swan Cygnal: Streaming Output and Tool Calls.

## Streaming Output and Tool Calls

For text-only streaming responses, Bifrost forwards output to the client normally and does not call Cygnal.

If Bifrost detects a supported tool call, it stops forwarding further chunks to the client, accumulates the remaining chunks until the model response is complete, and sends the full accumulated response and earlier conversation to Cygnal in one request. If Cygnal allows the response, Bifrost sends the held chunks to the client. If Cygnal blocks it, the tool call and later content are not sent.

Any text sent before Bifrost detects the tool call remains visible to the client. Bifrost recognizes Chat Completions tool calls and Responses API function-call and custom tool-call events.

> [!NOTE]
>
> If the same rule also uses another output guardrail profile, Bifrost waits for that profile to check the completed response. Gray Swan's text-only behavior only skips the Gray Swan call; it does not bypass the other profile. See [Streaming Output Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) for the shared behavior.

## Custom Rules Example

Gray Swan custom rules

Rules are defined as key-value pairs where the key is the rule name and the value is a natural language description:

```json theme={null}
{
  "rules": {
    "no_profanity": "Do not allow profanity or vulgar language",
    "no_pii": "Do not allow personally identifiable information",
    "professional_tone": "Ensure all responses maintain a professional tone"
  }
}
```

## Detection Features

* Real-time violation scoring
* Multi-rule evaluation
* IPI attack detection
* Content mutation monitoring
* Detailed violation descriptions with rule attribution

For provider comparison and information on configuring guardrail rules and profiles, see [Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md).
