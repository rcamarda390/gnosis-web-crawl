---
title: "v2.2.0: 🐙 Closed GitHub Issues (cont. 5)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐙 Closed GitHub Issues (cont. 5)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-11.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-13.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐙 Closed GitHub Issues (cont. 5).

## 🐙 Closed GitHub Issues (cont. 5)

* fix: Responses namespace tools are now flattened in core for every provider whose wire does not support the type (Anthropic, Gemini, Vertex, Bedrock Converse, DeepSeek, and every OpenAI-compatible third party), with nested functions renamed to <namespace>__<function> so two namespaces that share a function name no longer collide into an upstream Tool names must be unique 400; returned function_call items are mapped back to the bare name plus namespace (unary and streaming), prior-turn calls carrying namespace and tool_choice names are re-aliased to match, and a name that is still duplicated after flattening or a tool_choice that matches several namespaces is rejected with a clear 400 before reaching the provider. Bedrock answers namespace support from its own surface resolver via the new optional ResponsesNamespaceToolProvider interface. A datasheet row supports_namespace_tools (new ModelCapabilities field and ModelCaps.SupportsNamespaceTools) overrides the per-provider default for a (provider, model) pair; with no row the default applies. A row can only narrow within what the wire can carry: the Anthropic Messages API (Anthropic, Claude on Azure or Bedrock Mantle), the Gemini API (Gemini, Vertex) and Bedrock Converse have no namespace container, so they answer false regardless of the row and always flatten. Flattened names honour the target wire's documented tool-name limit, 64 characters of [A-Za-z0-9_-] for OpenAI-compatible wires, Bedrock Converse and Fireworks, 128 for Anthropic, and 128 with . and : allowed for Gemini and Vertex, overridable per model through the datasheet row tool_name_max_length (a row below 10 cannot hold the hashed form and is ignored); a longer alias becomes an 8-hex hash prefix plus the function name, deterministically, so history and tool_choice re-alias to the same string. The alias map travels on the prepared request (BifrostResponsesRequest.NamespaceToolAliases) and is applied to that attempt's response, unary and streaming; nothing is kept on the request context or in process-wide state

## 🐙 Closed GitHub Issues (cont. 6)

* fix: drop namespace tools whose name Amazon Bedrock reserves (web, image_gen, browser, python) on the Bedrock and Bedrock Mantle Responses paths instead of forwarding them into a tools.namespace collision 400; a dropped Codex web namespace becomes the hosted web_search tool on Bedrock Mantle
* fix: Bedrock Mantle chat streaming no longer drops the usage-only chunk that arrives after finish_reason; ProviderSendsDoneMarker now treats bedrock_mantle (and the legacy Mantle route under the bedrock key) as sending [DONE], so streamed usage and cost are recorded
* fix: default_request_timeout_in_seconds now bounds the wait for response headers on streaming requests, and cancelling a request now closes the upstream socket. Every fasthttp client is driven through a Bifrost-owned RoundTripper (core/providers/utils/roundtripper.go) that applies the client's read/write timeouts and the request context to the request write and the header wait, then lifts the socket deadline once headers are parsed so stream_idle_timeout_in_seconds remains the only bound on the body. BuildStreamingClient and BuildLargeResponseClient no longer zero the timeouts. An upstream that accepts the connection and never answers now fails with 504 RequestTimedOut after the request timeout and the request's fallbacks are used, instead of pinning the provider worker until the upstream closes the socket; MakeRequestWithContext no longer leaves a background client.Do running until ReadTimeout after its context is cancelled
* fix: unary large-response downloads (FinalizeResponseWithLargeDetection) now bound every body read with stream_idle_timeout_in_seconds and close the upstream socket on request cancellation, mirroring the streamed passthrough path; a stall during the prefetch surfaces as 504 RequestTimedOut instead of pinning the provider worker, and a stall while the transport drains the LargeResponseReader fails the read with the idle-timeout error instead of blocking the writer indefinitely
