---
title: "How Aperture works: Telemetry capture"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/how-aperture-works.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use How Aperture works: Telemetry capture."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-how-aperture-works.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-how-aperture-works-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-how-aperture-works-4.md
---

# How Aperture works

> Source: https://tailscale.com/docs/aperture/how-aperture-works.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Aperture works: Telemetry capture.

## Telemetry capture

The capture system records everything needed to reconstruct and analyze each LLM interaction:

* Request data: HTTP method, path, full body, and headers. In stored captures, Aperture redacts the values of standard upstream authentication headers and of headers that providers or grants add through add_headers. Other headers, including client-supplied custom headers, remain in plaintext in local captures until Aperture removes the captured content. They also remain in S3 objects that Aperture exported earlier until you remove those objects.
* Response data: Status code, headers, and full response body.
* Extracted metrics: Token counts by type (input, output, cached, and reasoning), model name, request duration, and tool use count.
* Session context: Session ID linking related requests with supported providers and agents such as Claude Code and Codex.

The proxy processes telemetry asynchronously after the response completes, so clients receive responses without significant delay.

You can configure how long Aperture keeps captured content. With zero retention (duration: "0", require_export: false), Aperture does not store captured request and response bodies, headers, or raw HTTP bytes. Usage metrics remain available. Capture retention does not delete Aperture Chat conversation history, and it does not stop most configured hooks from sending content. If you combine zero retention with purge: ["captures", "tools"], Aperture skips tool extraction, so tool-call-triggered hooks do not fire. For the controls and instructions, refer to [Privacy and data retention][docs-aperture-privacy].

The proxy handles two technical challenges transparently:

* Compression: The proxy decompresses response bodies that arrive compressed (gzip, deflate, or Brotli) before storing them.
* Streaming: For streaming responses (Server-Sent Events), the proxy reconstructs a complete response object from the event stream for consistent metric extraction.

## Session tracking

A single coding task or conversation typically involves many LLM requests. A user running Claude Code can generate 50 or more requests while debugging one issue. Without grouping, these appear as 50 unrelated events. With session tracking, they form a coherent unit you can analyze as a whole.

Aperture identifies sessions using client-supplied identifiers or, when possible, a fingerprint of conversation content. The following table shows common cases:

| Client type    | Identification method                                                           |
| :------------- | :------------------------------------------------------------------------------ |
| Claude Code    | Session ID included in each request body                                        |
| OpenAI Codex   | Session ID sent as HTTP header                                                  |
| OpenAI Chat    | Fingerprint generated from conversation content                                 |
| Other requests | A new random ID for each request, so each request appears as a separate session |

When Aperture can identify related requests, it groups them into a session. Users review their own sessions on the [Sessions page][docs-aperture-chat-sessions] in Chat. Admins review sessions across the organization on the admin dashboard's [Logs page][docs-aperture-dashboard-admin-logs]. Grouping requests by session helps you trace a task and compare costs across conversations. Aperture cannot group requests that have a random fallback ID.

Hooks receive the same session ID as metadata.session_id at every stage, so a hook can correlate the requests in one session. For details, refer to [hook metadata][docs-aperture-hook-metadata].
