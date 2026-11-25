---
title: "Aperture configuration reference: Hook grants (cont. 10)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Hook grants (cont. 10)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-21.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-23.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Hook grants (cont. 10).

## Hook grants (cont. 10)

| Field           | Type   | Required | Default                           | Description                                                                                               |
| --------------- | ------ | -------- | --------------------------------- | --------------------------------------------------------------------------------------------------------- |
| action        | string | Yes      | N/A                               | How to handle the response. Valid values: allow, block, modify.                                     |
| status_code   | int    | No       | 403                             | HTTP status code returned to the client. Applies to block only.                                         |
| message       | string | No       | "response blocked by guardrail" | Error message returned to the client. Applies to block only.                                            |
| response_text | string | No       | N/A                               | Replacement text for the window. Applies to modify only.                                                |
| tool_calls    | array  | No       | N/A                               | Edits to individual tool calls. Applies to modify only. Refer to [edit tool calls][ar-edit-tool-calls]. |
| response_body | object | No       | N/A                               | Replacement for the whole response body. Applies to modify on complete (non-streamed) responses only.   |

The actions:

## Hook grants (cont. 11)

* allow: The client receives the provider's response unchanged.
* block: The client receives a format-specific error response with the status_code and message, or the message as a normal answer if the hook sets block_response to "message". The provider call has already happened and is billed.
* modify with response_text: Aperture writes the text into the first text part, or stream event, and empties the others, so the response keeps its shape, streamed or not.
* modify with tool_calls: Aperture edits, replaces, or removes the tool calls that the reply names. Aperture applies tool call edits after response_text or response_body.
* modify with response_body: Aperture replaces the whole body. If the hook returns a non-object, Aperture ignores it.

On a complete response, response_body takes precedence: if a reply sets both response_body and response_text, Aperture ignores response_text. On a streamed response, Aperture ignores response_body and applies response_text if the reply sets it. In both cases, Aperture applies the reply's tool_calls edits.

Aperture doesn't call pre_response hooks for error responses from the provider. After a hook modifies or blocks a response, the request logs and the asynchronous hooks show what the client received. Aperture keeps the original as a [revision][ar-revisions]. Token usage, cost, and quotas still come from the provider's response.

When a hook blocks a request or response, the client receives an error envelope that matches the API format of the original request:
