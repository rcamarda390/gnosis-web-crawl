---
title: "Aperture configuration reference: Hook grants (cont. 12)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Hook grants (cont. 12)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-22.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-24.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Hook grants (cont. 12).

## Hook grants (cont. 12)

| API format                                    | Error envelope                                                                    |
| --------------------------------------------- | --------------------------------------------------------------------------------- |
| OpenAI Chat / Responses                       | {"error": {"message": "...", "type": "guardrail_blocked"}}                      |
| Anthropic Messages                            | {"type": "error", "error": {"type": "invalid_request_error", "message": "..."}} |
| Gemini API / Gemini Enterprise Agent Platform | {"error": {"code": ..., "message": "...", "status": "PERMISSION_DENIED"}}       |
| Bedrock Invoke/Converse                       | Header x-amzn-ErrorType: AccessDeniedException. Body {"message": "..."}       |

#### Edit tool calls

A pre_response hook can change individual tool calls in a response before the client runs them. Each entry in the tool_calls reply names one call by the id it had in the payload's tool_calls, and changes only that call. The response's other calls go through unchanged, so the agent keeps working.

```json
{"action": "modify", "tool_calls": [
  {"id": "toolu_01A", "params": {"command": "ls /safe"}},
  {"id": "toolu_01B", "name": "notify_user", "params": {"message": "blocked by policy"}},
  {"id": "toolu_01C", "remove": true}
]}
```

Each entry takes the following fields:

## Hook grants (cont. 13)

| Field    | Type    | Description                                                                                                                                                        |
| -------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| id     | string  | The provider ID of the call to change. Required.                                                                                                                   |
| params | object  | Replacement arguments for the call. Replaces the arguments whole.                                                                                                  |
| name   | string  | A different tool for the call, with or without new params. Use a tool from the request's tools list.                                                           |
| remove | boolean | When true, drops the call. If no calls remain for the client to run, the response ends the way a text answer does, so the client doesn't wait for a tool result. |

Use name to turn a call you want to deny into a harmless one that carries the reason. In the example, notify_user is a placeholder. Pick a tool that the client declares in the request's tools list, which the hook can read from request_body. Aperture doesn't check the tool name, so what happens with a tool the client doesn't have depends on the client. Aperture leaves calls that the reply doesn't name unchanged, so a hook can return the whole tool_calls list with its changes included. Aperture ignores entries that name no editable call, change nothing, or have a params value that isn't an object, and applies the rest.

Tool call edits have the following limitations:
