---
title: "Overview: Choose Which Tool Calls to Guard"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Choose Which Tool Calls to Guard."
relates_to: ["bifrost-enterprise-guardrails", "bifrost-enterprise-guardrails-4", "bifrost-enterprise-guardrails-6"]
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Choose Which Tool Calls to Guard.

## Choose Which Tool Calls to Guard

* **MCP Client** is populated from configured clients that are enabled.
* **MCP Tool** is populated from their currently discovered tools.
* **Tool Argument** shows a searchable dropdown of top-level string, number, and boolean input-schema fields when one MCP tool is selected with the `=` operator. You can also enter an argument name manually.

MCP rules can additionally use the shared identity fields listed under [Guardrail Targets](#guardrail-targets).

<Note>
  All supported guardrail providers can be linked to MCP rules without separate MCP-specific provider setup. Provider capabilities still apply: only providers listed in [Guardrail Redaction](/enterprise/guardrails/redaction) support Bifrost-managed redaction, while other providers may detect, block, or return provider-managed transformations.
</Note>

MCP rules use the same linked profiles, sampling, and timeout settings as LLM rules. See [Creating Rules](#creating-rules) for configuration and [CEL Expression Examples](#cel-expression-examples) for targeting examples.

***

## Streaming Output Guardrails

Streaming delivery depends on what the matched output guardrails can do:

* Detect-only and logs-only rules observe the stream without delaying client delivery.
* Runtime redaction checks buffered text segments and releases the resulting safe text as the response is generated.
* If any matched rule can block, Bifrost holds the complete stream until generation and guardrail evaluation finish. If `stream_replay_event_interval_ms` is positive, an allowed stream is replayed with that delay between buffered events; otherwise, it is delivered immediately. A blocked stream returns the guardrail intervention instead.

Replay pacing is disabled by default. The dashboard initializes the event interval to `25` milliseconds when pacing is enabled, while `0` sends all buffered events immediately. If multiple matched block-capable rules configure different intervals, Bifrost uses the largest value. This behavior applies to streaming Chat Completions, Text Completions, and Responses API requests.

Input guardrails still check the request before Bifrost sends it to the LLM provider.

<Note>
  Gray Swan is a tool-call-specific exception. Text-only streams are delivered directly to the client and are not sent to Cygnal. See [Gray Swan Cygnal](/integrations/guardrails/grayswan#streaming-output-and-tool-calls) for the full behavior.
</Note>

<Note>
  If the same rule also uses another output guardrail profile, Bifrost waits for that profile to check the completed response. Gray Swan's text-only behavior only skips the Gray Swan call; it does not bypass the other profile.
</Note>

***

## Guardrail Rules

Guardrail Rules are custom policies that define when and how content validation occurs. Rules use CEL (Common Expression Language) expressions to evaluate requests and can be linked to one or more profiles for execution.

<Frame>
  <img src="https://mintcdn.com/bifrost/m_4RtwuMTh36NhoD/media/guardrails/ui-guardrail-rule-target-selection.png?fit=max&auto=format&n=m_4RtwuMTh36NhoD&q=85&s=f062bb5e11e687591a2d1382b7ffe5ad" alt="Guardrail rule editor showing LLM and MCP target options, input and output phase choices, linked profiles, sampling rate, and timeout" width="3024" height="1694" data-path="media/guardrails/ui-guardrail-rule-target-selection.png" />
</Frame>
