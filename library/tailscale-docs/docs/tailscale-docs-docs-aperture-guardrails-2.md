---
title: "Guardrails: Failure behavior"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/guardrails.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Guardrails: Failure behavior."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-guardrails.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-guardrails-3.md
---

# Guardrails

> Source: https://tailscale.com/docs/aperture/guardrails.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: Failure behavior.

## Failure behavior

The fail_policy setting on each hook definition controls what happens when Aperture cannot reach a guardrail endpoint or the endpoint returns an error:

* fail_open (default): The request or response proceeds as if the guardrail returned allow. This preserves availability when a guardrail is unhealthy, at the cost of skipping enforcement.
* fail_closed: Aperture blocks the request or response, by default with an HTTP 503 error. This preserves enforcement at the cost of availability.

Aperture rejects a configuration that sets fail_policy to any other value.

Choose fail_closed for guardrails where enforcement is mandatory, such as PII scrubbing where you require enforcement. Choose fail_open (or accept the default) for guardrails where availability matters more than enforcement, such as content classification.

## Blocks as messages

By default, a block or a fail_closed failure returns an error status to the client. Many agents treat an error as temporary and retry the same request, so a blocked request can repeat until the agent gives up. To avoid this, set block_response (for blocks) or fail_response (for failures) to "message" on the hook definition. The client then receives a successful response that contains the guardrail's message as the model's answer, with no tool calls, so the agent shows the message to the user and ends its turn. For details, refer to [block and failure responses][docs-configuration-block-responses].

For the Aperture user, a block sent as a message looks like an ordinary answer from the model. The message is the only sign that a guardrail acted, so write block messages that name the policy and tell the user whom to contact. For example: Blocked by the Example AI policy: destructive shell command. Ask in #ai-platform.

A guardrail that edits tool calls is also visible to users: their agent runs a different command than the model proposed, or skips one. Models often notice the change and mention it. For how this looks to users, refer to [requests blocked or changed by a guardrail][docs-troubleshooting-guardrails].

## Guardrails versus integration hooks

Guardrails use the pre_request, pre_response, and tool_call_pre_response events, which are synchronous. Aperture waits for the guardrail response before it forwards the request or returns the response, so the guardrail can block or modify it inline.

Integration hooks such as [Cerbos][docs-integrate-cerbos] and [Oso][docs-integrate-oso] use entire_request or tool_call_entire_request events. These are asynchronous: Aperture calls the hook in the background after the response completes. Asynchronous hooks cannot block or modify requests. They are designed for observation, authorization decisions, and audit logging.

Zero retention (duration: "0", require_export: false) controls stored proxy captures, not the data sent to hooks. Pre-request guardrails still receive the request data that their grants select. Pre-response guardrails still receive the model output, including tool calls, that their grants select. Post-response entire_request hooks can still receive the request and response body fields that their grants allow. If you also set purge: ["captures", "tools"], Aperture skips tool extraction, so tool_call_entire_request hooks do not fire. Audit hook events and allowed fields separately from capture retention.

If you need to enforce policies before the request reaches the provider, use a guardrail with pre_request. If you need to check model output or tool calls before the client receives them, use a guardrail with pre_response or tool_call_pre_response. If you need to observe completed requests or send data to an external authorization or logging system, use an integration hook with entire_request or tool_call_entire_request.
