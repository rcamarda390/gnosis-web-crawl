---
title: "Aperture configuration reference: Hook grants"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Hook grants."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-16.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-18.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Hook grants.

## Hook grants

To trigger a hook, add a send_hooks entry to a capability in the grants section. Hook grants specify which requests trigger the hook and what data to send.

```json
{
  "grants": [
    {
      "src": ["*"],
      "app": {
        "tailscale.com/cap/aperture": [
          {
            "models": "**",
            "send_hooks": [
              {
                "name": "oso",
                "events": ["tool_call_entire_request"],
                "send": ["tools", "user_message", "request_body", "response_body"],
              },
            ],
          },
        ],
      },
    },
  ]
}
```

Each send_hooks entry contains the following fields:

| Field    | Type   | Description                                                        |
| -------- | ------ | ------------------------------------------------------------------ |
| name   | string | Key referencing a hook specified in the top-level hooks section. |
| events | array  | Event types that trigger the hook.                                 |
| send   | array  | List of data types to include in the hook payload.                 |

#### Hook events

## Hook grants (cont. 1)

| Event                      | Description                                                                                                                                                                                                                                                                                      |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| pre_request              | Fires before the provider call. Synchronous: Aperture waits for the hook response. The hook can allow, block, or modify the request.                                                                                                                                                             |
| pre_response             | Fires on every successful (2xx) response before the client receives it: once for a complete response, and once per window for a streamed response. Synchronous. The hook can allow or block the response, replace its text, or edit its tool calls.                                              |
| tool_call_pre_response   | Like pre_response, but fires only on responses, or stream windows, that contain tool calls. Synchronous. The hook can allow or block the response, or edit, replace, or remove individual tool calls. To drop some calls and let the rest of the response through, use modify with remove. |
| entire_request           | Fires for every completed request. Asynchronous: does not affect the request or response.                                                                                                                                                                                                        |
