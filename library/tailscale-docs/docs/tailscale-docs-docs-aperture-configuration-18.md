---
title: "Aperture configuration reference: Hook grants (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Hook grants (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-17.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-19.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Hook grants (cont. 2).

## Hook grants (cont. 2)

| Event                      | Description                                                                                                                                                                                                                                                                                      |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| tool_call_entire_request | Fires once after the response completes if any message in the response contained tool calls. Asynchronous: does not affect the request or response.                                                                                                                                              |

A hook subscribed to both pre_response and tool_call_pre_response is called once where both apply. The same is true for a hook subscribed to both entire_request and tool_call_entire_request.

In this topic, *pre_response hooks* means hooks subscribed to pre_response, tool_call_pre_response, or both. Both events run at the same stage, and the settings and behavior described for pre_response hooks apply to both.

#### Hook send types

The send array specifies which data to include in the POST payload sent to the hook endpoint:

## Hook grants (cont. 3)

| Field            | Description                                                                                                                                                                                                                                      |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| tools          | Adds a tool_calls array to the payload, with each tool call's name and params. At pre_response, each call also includes its provider id, which a hook uses to [edit the call][ar-edit-tool-calls]. Calls at other stages have no id. |
| request_body   | The original request body sent to the LLM.                                                                                                                                                                                                       |
| user_message   | The user's message from the request.                                                                                                                                                                                                             |
| response_body  | The reconstructed response body JSON. At pre_response, this is the provider's response, or for a streamed response, the response so far. A pre_response hook that receives response_body also receives response_window.                  |
| raw_responses  | Array of raw SSE messages (for streaming) or single response object.                                                                                                                                                                             |
