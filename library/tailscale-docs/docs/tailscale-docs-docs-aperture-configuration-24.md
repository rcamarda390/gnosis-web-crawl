---
title: "Aperture configuration reference: Hook grants (cont. 14)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Hook grants (cont. 14)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-23.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-25.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Hook grants (cont. 14).

## Hook grants (cont. 14)

* A hook can edit only calls that the client runs and that have a provider ID. Calls the provider has already run, such as Anthropic server tools or OpenAI Responses web search, aren't editable. Gemini 2.5 on Vertex sends no IDs, so its calls aren't editable.
* A hook can't add a call.
* Aperture re-encodes the arguments, so their key order isn't kept.
* The provider keeps what it generated. With OpenAI Responses state (store with previous_response_id), the next turn continues from the original call, not the edited one. With other APIs, the client's history carries the edit, but models often notice it. They might apologize for the mismatch or repeat the original call.

#### Block and failure responses

By default, a block returns an error status to the client. Many agents treat an error as temporary and send the same request again, so a blocked request can repeat until the agent gives up. Set block_response to "message" to return the block message as the model's answer instead. The client receives a successful response in the format it asked for, with no tool calls, so the agent shows the message and ends its turn. fail_response does the same for a hook that fails under fail_closed.

```json
{
  "hooks": {
    "guardrail": {
      "url": "https://guardrail.example.ts.net/check",
      "fail_policy": "fail_closed",
      "block_response": "message",
      "fail_response": "error"
    }
  }
}
```

The two settings are independent, and each accepts "error" (the default) or "message":

## Hook grants (cont. 15)

* "error": For a block, the client receives the hook's status_code (default 403). For a failure, the client receives 503 with the message guardrail hook unavailable. Both use the error envelope for the client's API format.
* "message": The client receives HTTP 200 and a response in the format it requested, streamed or not. The block message (or, for a failure, guardrail hook unavailable) is the assistant's whole answer, with a stop reason that isn't a tool call stop reason and no tool calls. Aperture ignores the hook's status_code.

Both settings apply to pre_request and pre_response hooks and to every API format, with one exception. For a Bedrock Invoke request to a model family that Aperture can't read, such as Amazon Nova, Llama, Titan, or Cohere, the client receives the error. Once a streamed response has started, its status can't change, so both settings end the stream the same way: the message becomes the last assistant text.

#### Streamed responses

pre_response hooks receive a streamed response in windows, and the client still receives the response as a stream:
