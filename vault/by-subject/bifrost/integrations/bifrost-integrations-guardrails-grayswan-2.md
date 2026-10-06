---
title: "Gray Swan Cygnal: Streaming Output and Tool Calls"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/grayswan.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Gray Swan Cygnal: Streaming Output and Tool Calls."
relates_to: ["bifrost-integrations-guardrails-grayswan"]
---

# Gray Swan Cygnal

> Source: https://docs.getbifrost.ai/integrations/guardrails/grayswan.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Gray Swan Cygnal: Streaming Output and Tool Calls.

## Streaming Output and Tool Calls

For text-only streaming responses, Bifrost forwards output to the client normally and does not call Cygnal.

If Bifrost detects a supported tool call, it stops forwarding further chunks to the client, accumulates the remaining chunks until the model response is complete, and sends the full accumulated response and earlier conversation to Cygnal in one request. If Cygnal allows the response, Bifrost sends the held chunks to the client. If Cygnal blocks it, the tool call and later content are not sent.

Any text sent before Bifrost detects the tool call remains visible to the client. Bifrost recognizes Chat Completions tool calls and Responses API function-call and custom tool-call events.

<Note>
  If the same rule also uses another output guardrail profile, Bifrost waits for that profile to check the completed response. Gray Swan's text-only behavior only skips the Gray Swan call; it does not bypass the other profile. See [Streaming Output Guardrails](/enterprise/guardrails#streaming-output-guardrails) for the shared behavior.
</Note>

## Custom Rules Example

<img src="https://mintcdn.com/bifrost/7-e0pMZ8jGgd-Kc4/media/guardrails/gray-swan-custom-rule.png?fit=max&auto=format&n=7-e0pMZ8jGgd-Kc4&q=85&s=6eb9596264134cc8a0abddecd340f7e2" alt="Gray Swan custom rules" width="1644" height="714" data-path="media/guardrails/gray-swan-custom-rule.png" />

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

For provider comparison and information on configuring guardrail rules and profiles, see [Guardrails](/enterprise/guardrails).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
