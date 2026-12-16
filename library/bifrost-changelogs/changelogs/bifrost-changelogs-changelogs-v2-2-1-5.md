---
title: "v2.2.1: 🐙 Closed GitHub Issues (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.1: 🐙 Closed GitHub Issues (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-6.md
---

# v2.2.1

> Source: https://docs.getbifrost.ai/changelogs/v2.2.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.1: 🐙 Closed GitHub Issues (cont. 3).

## 🐙 Closed GitHub Issues (cont. 3)

* fix: the Cohere-compatible route converts fallback responses from non-Cohere providers into the Cohere v2 shape (message, finish_reason) via ToCohereChatResponse, instead of returning the raw Bifrost normalized response the Cohere SDK cannot parse
* fix: clearer error message in the Anthropic integration
* \[fix]: preserve Gemini 3.1 Flash-Lite minimal thinking on Gemini and Vertex [@Javtor](https://github.com/Javtor)
* fix: the Anthropic raw-body request path strips the server-side thread field before the wire on both messages and count\_tokens (thread state is bound to the creating account and cannot survive Bifrost's per-request key selection, retries, or fallbacks; the HTTP transport refuses continuations outright), AnthropicMessageErrorStruct gains an optional details object with error_code so error envelopes can carry the machine-readable codes clients key their recovery on, and LargePayloadMetadata gains ThreadType so the refusal also works when large-payload mode skips body parsing (populated by the enterprise metadata extractor)
* \[fix]: MCP tool schemas keep one property order across tool syncs [@dougcalobrisi](https://github.com/dougcalobrisi)
* feat: WhiteList and BlackList entries that start with regex: are RE2 patterns. MatchEntry compiles them once as a case-insensitive full match, Validate refuses a pattern that is empty, * or does not compile, and the list-models pipeline never surfaces a pattern as a model. Plain entries keep their exact, case-insensitive match

## 🐙 Closed GitHub Issues (cont. 4)

* fix: fasthttp-level stale-connection retries no longer multiply max_retries. contextTransport.RoundTrip reports a failure before response headers on a freshly dialed socket with retry=false, so network.StaleConnectionRetryIfErr only walks past pooled keep-alive sockets the upstream closed while idle; an upstream that closes a fresh connection without answering now costs exactly one attempt of Bifrost's own retry budget instead of up to four. The retry backoff also ends as soon as the request context is cancelled, so a worker is freed immediately instead of after up to retry_backoff_max
* \[fix]: Gemini provider - preserve inline image and audio data in chat completions responses [@Atharva-Kanherkar](https://github.com/Atharva-Kanherkar)
* \[fix]: route opencode-zen Responses calls through /v1/chat/completions, which its upstream does not serve on /v1/responses [@miguelchico](https://github.com/miguelchico)
* feat: the namespace-tool names a provider reserves for its own server tools (web, image_gen, browser, python on Bedrock and Bedrock Mantle) are now read from the datasheet row reserved_tool_namespaces (new ModelCapabilities field and ModelCaps.ReservedToolNamespaces) for the base provider and canonical model; a non-empty row replaces the hardcoded list, an absent or empty row keeps it, so any OpenAI-wire provider can reserve names through a row without a code change
* fix: Codex >= 0.147 wraps its default tools in a namespace literally named functions (openai/codex#37022), which Bedrock Mantle reserves and rejects with User-defined namespace 'functions' collides with an existing tool namespace. Core now unwraps that namespace to top-level tools, unprefixed, for every provider before dispatch; Codex treats the bare name and the explicit functions namespace as the same tool, so no mapping back is needed; a description on the functions namespace is prepended to each hoisted member, as flattening does
