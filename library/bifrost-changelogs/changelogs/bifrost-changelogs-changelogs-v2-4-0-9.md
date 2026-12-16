---
title: "v2.4.0: 🐙 Closed GitHub Issues (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.4.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.4.0: 🐙 Closed GitHub Issues (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-8.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-10.md
---

# v2.4.0

> Source: https://docs.getbifrost.ai/changelogs/v2.4.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.4.0: 🐙 Closed GitHub Issues (cont. 4).

## 🐙 Closed GitHub Issues (cont. 4)

* fix: Bedrock streams report a connection lost after the 200 as a 502 from upstream, so Anthropic clients get a retryable api\_error instead of invalid\_request\_error (thanks [@dinhxuanvu](https://github.com/dinhxuanvu)!)
* fix: Bedrock requests that fail to connect report a 502 from upstream with type provider\_connection\_failed instead of resolving to 400 (thanks [@dinhxuanvu](https://github.com/dinhxuanvu)!)
* fix: OpenAI-compatible chat streams forward deltas that carry only extra\_content (thanks [@Javtor](https://github.com/Javtor)!)
* fix: Bedrock chat tool messages whose content is a single text block render like the equivalent string, so the prompt cache holds across turns; the block's cache\_control still becomes the cachePoint after the toolResult
* fix: Anthropic web search on chat completions keeps the streamed server\_tool\_use query server-side instead of emitting an orphan tool\_calls delta, and web\_search\_result\_location citations map to annotations\[].url\_citation (thanks [@brianhadley2026](https://github.com/brianhadley2026)!)
* fix: OpenAI Responses requests keep the id and status of a native web\_search\_call, which OpenAI and Codex backends require on replay (thanks [@pcbeingused333](https://github.com/pcbeingused333)!)
* fix: Bedrock invoke-with-response-stream ends a tool-call turn with stop\_reason tool\_use instead of end\_turn, matching the non-streaming invoke response (thanks [@pcbeingused333](https://github.com/pcbeingused333)!)
* fix: OpenAI passthrough with a caller ChatGPT/Codex token no longer swaps in a stored OpenAI API key, which the ChatGPT backend refused with api\_key\_not\_supported
* fix: gemini - image generation usage counts thoughtsTokenCount in output tokens (as image reasoning\_tokens) and round-trips it on /genai responses
* fix: Anthropic advisor iterations are billed at the advisor model's rate

## 🐙 Closed GitHub Issues (cont. 5)

* fix: Bedrock forwards tool strict to Converse toolSpec.strict for Claude, no longer rewrites the fallback-credit beta date, and drops the tool-schema pattern zai.glm-5.3 rejects
* fix: input\_image blocks inside tool outputs get the default detail
* fix: Responses reasoning delta events keep their required delta field
* fix: tool\_addition / tool\_removal blocks are stripped where the mid-conversation tool changes beta is unsupported, and thinking.display updates gets its beta or is downgraded
* fix: Responses WebSocket accepts response.interrupt
* fix: realtime turn lifecycles, logs and upstream errors are corrected, and the client socket closes when the upstream ends
* fix: OpenRouter image generation returns images from message.images and streamed delta.images
* fix: Databricks sends the output ceiling as max\_tokens and reasoning\_effort as output\_config.effort on adaptive-only Claude
* fix: unprefixed models on native decision routes are left to routing instead of being pinned to OpenAI or Typesafe
* fix: ListAllModels bounds each list-models page instead of the whole walk, aliases allowed only by regex entries are listed, and Vertex OAuth keys with deployments or allowlists list the Model Garden catalog
* fix: Vertex no longer refuses non-chat operations on aliases with a custom endpoint
* fix: held streams commit as soon as the upstream produces output
* fix: streaming spans carry token usage, chunk count and TTFC, plugin post-hook spans have real durations, background spans stay out of the overhead breakdown, and multi-turn MCP code-mode requests keep upstream time across turns
* fix: MCP returns a clear error on upstream input\_required, treats a 404 as a dead session only on revisions with sessions, and refreshes a rejected credential in the background when an auth retry is skipped

Framework

1.11.1
