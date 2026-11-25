---
title: "Aperture configuration reference: Hook grants (cont. 8)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Hook grants (cont. 8)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-20.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-22.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Hook grants (cont. 8).

## Hook grants (cont. 8)

```json
{"action": "allow"}
{"action": "block", "status_code": 403, "message": "Blocked by policy"}
{"action": "modify", "request_body": {}}
```

The response contains the following fields:

| Field          | Type   | Required              | Default                          | Description                                                          |
| -------------- | ------ | --------------------- | -------------------------------- | -------------------------------------------------------------------- |
| action       | string | Yes                   | N/A                              | How to handle the request. Valid values: allow, block, modify. |
| status_code  | int    | No                    | 403                            | HTTP status code returned to the client. Applies to block only.    |
| message      | string | No                    | "request blocked by guardrail" | Error message returned to the client. Applies to block only.       |
| request_body | object | Required for modify | N/A                              | Replacement request body forwarded to the provider.                  |

The three actions:

* allow: The request proceeds unchanged. Aperture ignores other fields.
* block: Aperture rejects the request without forwarding it to the provider. The client receives a format-specific error response with the status_code and message, or the message as a normal answer if the hook sets block_response to "message".
* modify: Aperture replaces the forwarded request body with the request_body from the hook response and continues to the provider. The request_body must be a JSON object. If the hook returns a non-object, Aperture treats the response as allow. Routing, quota, and pricing decisions happen before the hook runs and don't change.

## Hook grants (cont. 9)

At pre_request, the tool_calls field in the payload holds the tool calls from the last assistant turn, and it's read-only. Aperture ignores a tool_calls reply at this stage. To change a tool call, edit it at pre_response, before the client receives it. For details, refer to [edit tool calls][ar-edit-tool-calls].

##### pre_response replies

```json
{"action": "allow"}
{"action": "block", "status_code": 403, "message": "Blocked by policy"}
{"action": "modify", "response_text": "..."}
{"action": "modify", "tool_calls": [{"id": "toolu_01A", "remove": true}]}
```

A pre_response hook receives a complete response and a streamed response the same way. If the send array includes response_body, the payload also includes response_window:

```json
{"index": 0, "final": true, "text": "...", "context": "", "events": []}
```

The text field is the assistant's answer text in this window. A complete response is one window with final set to true. A streamed response is a series of windows. For each, events holds the window's raw stream events, and context holds up to max_buffer of the text the client already received. Use context to catch a match that spans two windows. The client already has that text, so a hook can't change it: response_text replaces only the current window's text. For details, refer to [streamed responses][ar-streamed-responses].

The response contains the following fields:
