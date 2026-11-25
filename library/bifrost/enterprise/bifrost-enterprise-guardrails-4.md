---
title: "Overview: MCP Guardrails"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: MCP Guardrails."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-5.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: MCP Guardrails.

## MCP Guardrails

MCP guardrails protect the actual tool-execution boundary, not merely the tool call proposed by an LLM.

After the rule's CEL expression matches, Bifrost applies the selected phase:

| Apply on | Flow |
| - | - |
| Before tool call (input) | Inspect arguments → allow or redact and execute; block → stop before execution |
| After tool result (output) | Execute tool → inspect a successful text-bearing result → allow or redact and return; block → do not return the result |
| Both (both) | Run the input flow; if allowed, execute the tool and run the output flow. A block at either boundary stops processing |

MCP guardrail rule editor showing the MCP target, before and after execution phases, two linked profiles with their execution order, and MCP client and tool conditions

### Choose Which Tool Calls to Guard

* MCP Client is populated from configured clients that are enabled.
* MCP Tool is populated from their currently discovered tools.
* Tool Argument shows a searchable dropdown of top-level string, number, and boolean input-schema fields when one MCP tool is selected with the = operator. You can also enter an argument name manually.

MCP rules can additionally use the shared identity fields listed under Guardrail Targets.

> [!NOTE]
>
> All supported guardrail providers can be linked to MCP rules without separate MCP-specific provider setup. Provider capabilities still apply: only providers listed in [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md) support Bifrost-managed redaction, while other providers may detect, block, or return provider-managed transformations.

MCP rules use the same linked profiles, sampling, and timeout settings as LLM rules. See Creating Rules for configuration and CEL Expression Examples for targeting examples.

## Streaming Output Guardrails

Streaming delivery depends on what the matched output guardrails can do:

* Detect-only and logs-only rules observe the stream without delaying client delivery.
* Runtime redaction checks buffered text segments and releases the resulting safe text as the response is generated.
* If any matched rule can block, Bifrost holds the complete stream until generation and guardrail evaluation finish. If stream_replay_event_interval_ms is positive, an allowed stream is replayed with that delay between buffered events; otherwise, it is delivered immediately. A blocked stream returns the guardrail intervention instead.

Replay pacing is disabled by default. The dashboard initializes the event interval to 25 milliseconds when pacing is enabled, while 0 sends all buffered events immediately. If multiple matched block-capable rules configure different intervals, Bifrost uses the largest value. This behavior applies to streaming Chat Completions, Text Completions, and Responses API requests.

Input guardrails still check the request before Bifrost sends it to the LLM provider.

> [!NOTE]
>
> Gray Swan is a tool-call-specific exception. Text-only streams are delivered directly to the client and are not sent to Cygnal. See [Gray Swan Cygnal](by-subject/bifrost/integrations/bifrost-integrations-guardrails-grayswan.md) for the full behavior.

> [!NOTE]
>
> If the same rule also uses another output guardrail profile, Bifrost waits for that profile to check the completed response. Gray Swan's text-only behavior only skips the Gray Swan call; it does not bypass the other profile.

> [!NOTE]
>
> Noma Security is a block-capable exception. When the only enforced output rule matching a request has Noma as its only profile, Bifrost releases text progressively as Noma clears it instead of holding the complete stream. See [Noma Security](by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security.md) for the conditions.
