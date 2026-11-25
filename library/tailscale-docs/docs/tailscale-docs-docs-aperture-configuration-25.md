---
title: "Aperture configuration reference: Hook grants (cont. 16)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Hook grants (cont. 16)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-24.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-26.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Hook grants (cont. 16).

## Hook grants (cont. 16)

* Text: Aperture cuts the text into windows of up to max_buffer (default 4KB), and calls the hook once per window before it sends that window to the client. A window always ends on a stream event boundary, so one event larger than max_buffer is a window on its own. When multiple hooks apply, windows follow the smallest max_buffer. A small value keeps the client streaming smoothly. A value larger than any answer makes one call on the whole response.
* Tool calls: Aperture always holds a tool call whole, whatever max_buffer is. From a tool call's first event, Aperture holds the rest of the response, then makes one call for all the response's tool calls. Aperture holds up to 8 MB. Past that, the fail_policy applies: a fail_closed hook ends the response without the tool calls, and otherwise Aperture releases them unchecked.
* Keepalives: While a hook decides or a tool call is held, Aperture sends the client a keepalive after 10 seconds without data, so the connection stays open. Bedrock streams have no keepalive, so a Bedrock client waits silently. Use the hook's timeout to bound how long it takes.
* Blocks after the stream starts: A block before anything reaches the client returns a normal error response. After the stream starts (including after a keepalive), the status can't change. Aperture ends the stream validly instead: it drops held events, including tool calls, and sends the block message as the last assistant text with a stop reason that isn't a tool call stop reason.

Each window's payload includes the same send fields as a complete response: request_body and user_message as the provider received them, response_body as the response so far, and tools as its tool calls so far, with their IDs.

#### Revisions

## Hook grants (cont. 17)

When a hook modifies a request or response, or blocks a response, Aperture records a revision: the message as that hook received it, with its stage, hook key, and action (modify, block, or failed_closed). A stage's first revision is the original, which is the request the client sent or the response the provider returned. Each later revision is the previous hook's output. Hooks that allow add no revision.

Revisions keep the original content that guardrails changed, while the request logs and request_body and response_body show the final versions. Aperture stores revisions with the request capture, under the same retention and redaction as the other bodies. To send them to an entire_request or tool_call_entire_request hook, add revisions to its send array:

```json
{
  "revisions": [
    {"stage": "pre_response", "hook": "guardrail", "action": "modify", "message": {"status_code": 200, "body": {}}}
  ]
}
```

#### Hook chains

When multiple synchronous hooks match the same stage of a request, Aperture calls them one at a time in the following order. pre_request hooks form one chain, and pre_response and tool_call_pre_response hooks form another.

Ordering: Hooks with higher preference values run first. For example, preference: 10 runs before preference: 0, the default. Hooks with equal preference run alphabetically by hook key: audit-a runs before audit-z.

Chain execution:

* allow is a no-op. The chain proceeds to the next hook with the current request or response.
* modify rewrites the request body, or the response text and tool calls, in place. The next hook in the chain receives the modified version, not the original. A tool call that an earlier hook removed is gone for later hooks.
* block terminates the chain immediately. Hooks later in the chain do not run, and the client receives the block response.
