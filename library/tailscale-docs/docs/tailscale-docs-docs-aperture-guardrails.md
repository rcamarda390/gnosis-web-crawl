---
title: "Guardrails"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/guardrails.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Guardrails."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-guardrails-2.md
---

# Guardrails

> Source: https://tailscale.com/docs/aperture/guardrails.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails.

Last validated Nov 10, 2026

Guardrails are synchronous hooks that let you inspect, modify, or block LLM traffic at the gateway. A request guardrail acts on a request before Aperture forwards it to the model provider. A response guardrail acts on the provider's response before Aperture returns it to the client. Use guardrails to enforce security policies, scrub PII, restrict tool usage, or stop unsafe tool calls before an agent runs them.

## How guardrails work

A guardrail is an HTTP endpoint you deploy. A matching grant selects the data that Aperture sends to the endpoint. The endpoint returns one of three actions: allow, block, or modify. If you host the endpoint outside your tailnet, the selected data leaves your tailnet when Aperture calls it.

Guardrails use one of three events:

* pre_request: Fires when Aperture receives a request from a client, before Aperture forwards the request to the upstream provider.
* pre_response: Fires on every successful response, before Aperture returns it to the client. For a streamed response, Aperture calls the guardrail once per window of text, and the client still receives a stream.
* tool_call_pre_response: Like pre_response, but fires only on responses that contain tool calls. A block from this event blocks the whole response. To drop only some tool calls, use modify.

Define the endpoint in the Aperture configuration's [hooks][docs-configuration-hooks] section. Then add send_hooks with one or more of these events to a grant. The grant selects whose requests trigger the hook and what data the endpoint receives. When a request or response matches the grant, Aperture calls your endpoint and waits for its response before it continues.

## Actions

A guardrail returns one of three actions:

* Allow: The request or response proceeds unchanged. Use this when the guardrail inspects the traffic and finds nothing to act on.
* Block: Aperture rejects the request or response. By default, the client receives an error response with a status code and message. A blocked request never reaches the provider. A blocked response has already reached Aperture, so the provider call is billed. Use this for hard enforcement, such as rejecting requests that contain PII or violate a policy you define.
* Modify: The guardrail returns a replacement. On a request, it replaces the request body, which Aperture forwards to the provider instead of the original. Use this to scrub sensitive data, remove tool declarations, or rewrite content before it reaches the LLM. On a response, it can replace the response text, replace a complete response body, or [edit individual tool calls][docs-configuration-edit-tool-calls]: change a call's arguments, point it at another tool, or remove it. The response's other tool calls go through, so the agent keeps working.

## Hook chains

You can stack multiple guardrails on the same request or response. When multiple guardrails match the same stage, Aperture calls them sequentially:

1. Guardrails run in order of descending preference (higher values first), with alphabetical order by hook key as the tiebreak.
2. An allow response is a no-op: the chain proceeds to the next guardrail.
3. A modify response rewrites the request or response in place. The next guardrail in the chain receives the modified version.
4. A block response terminates the chain. No subsequent guardrails run.
