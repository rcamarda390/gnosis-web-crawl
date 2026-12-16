---
title: "v2.7.0: 🐙 Closed GitHub Issues"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.7.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.7.0: 🐙 Closed GitHub Issues."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0-3.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0-5.md
---

# v2.7.0

> Source: https://docs.getbifrost.ai/changelogs/v2.7.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.7.0: 🐙 Closed GitHub Issues.

## 🐙 Closed GitHub Issues

* [#5274](https://github.com/maximhq/bifrost/issues/5274) - reasoning\_details silently dropped from incoming OpenAI-compatible chat requests - Anthropic thinking-signature replay never reaches the provider
* [#9308](https://github.com/maximhq/bifrost/issues/9308) - Bedrock InvokeModel route silently drops Anthropic document blocks
* [#9516](https://github.com/maximhq/bifrost/issues/9516) - /bedrock invoke and Converse routes flatten tool_result content to its first text/JSON member, so images, documents and further text blocks never reach the model
* [#9857](https://github.com/maximhq/bifrost/issues/9857) - Firefox always shows the "Bifrost is upgrading" banner (modulepreload of the entry chunk fires an error event)

Core

1.17.0

## 🐙 Closed GitHub Issues (cont. 1)

* feat: Gemini and Vertex serve Responses requests through Google's Interactions API for previous_response_id, background: true, agents such as Deep Research and Google-run tool_search, with retrieve, cancel and delete
* feat: per-key and per-alias service_tier, sent on chat completions and Responses requests in place of the request's tier; an alias's tier overrides its key's
* feat: client_credentials auth type for upstream MCP servers, with client_secret_basic, client_secret_post and private_key_jwt client authentication
* feat: aws_sigv4 auth type for upstream MCP servers, signed with the default AWS credential chain and an optional assumed role
* feat: shared AWS SigV4 signing package; a Bedrock key with no static credentials loads the default credential chain once per region instead of on every request
* feat: upstream MCP notifications/progress on tools/call are relayed to a caller that sends a _meta.progressToken
* feat: relay async jobs - a relay route can declare a job that is polled and charged once when it finishes, callers' status checks are relayed free, and unsafe job ids are refused
* feat: relay body_overrides force JSON fields into the request body per relay and per route, with inherit_body_overrides on a route
* feat: relay route paths accept one middle `**`, and routes are tried most specific first instead of in list order
  > [!NOTE]
  >
  > A broad route no longer shadows a narrower one by sitting above it. A wildcard segment never matches . or .., and a dot-segment path that matches no route is refused.
* feat: typed prompt_cache_options.prewarm, prompt_cache_options.comparison_response_id and background_options on Responses requests
* feat: typed access_programs on Responses requests and responses, forwarded to OpenAI only
* feat: Vertex Gemini embedding models accept more than one input per request through :batchEmbedContents
