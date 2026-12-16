---
title: "v2.3.0: 🐞 Fixed (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐞 Fixed (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-16.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-18.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐞 Fixed (cont. 3).

## 🐞 Fixed (cont. 3)

* Caller Errors No Longer Run Catalog-Inferred Fallbacks - When the model catalog resolver added fallbacks on its own, a 400/409/413/415/422 from the primary (for example logprobs out of range) is now returned to the caller instead of being answered by a provider the caller never named. Caller- and routing-named fallbacks are unchanged. The Gemini raw generateContent path now forwards logprobs instead of stripping them
* Fallback Response Headers - When the primary and every fallback fail, the primary's error now goes out with the primary's own provider headers instead of the last fallback's, and a stream answered by a plugin on a fallback names that fallback in its routing headers
* Routing Tree Fixes - The Routing Tree view now shows more than 100 rules, and its CEL parser handles quotes, escapes and triple-quoted strings without splitting operators inside string literals (thanks [@Shashank2985](https://github.com/Shashank2985)!)
* Complexity Router Keeps Custom Provider Case - Custom provider names in the complexity router config keep their case, so a provider such as DeepInfra-Embeddings is found at warmup (thanks [@MohammadHijjawi97](https://github.com/MohammadHijjawi97)!)
* Complexity Router Classifier Kept on config.json Reload - A config.json complexity analyzer block that leaves out the classifier no longer resets the classifier chosen in the dashboard on a keyword-only edit. Also fixes a race where abandoning a request delivery could read a message the worker had already released
* Model Limits List Respects Data Scope - The paginated model config list now applies the caller's query scope
* Dashboard Rankings Under DAC - Under team, business unit or customer DAC, the Team, BU, Customer and User ranking tabs now group rows the caller may count but not name into one Other row, so each tab adds up to its total and matches the Overview

## 🐞 Fixed (cont. 4)

* Code Mode Tool Discovery Scoped to the Virtual Key - listToolFiles, readToolFile and getToolDocs now show only the tools the request's virtual key may execute
* MCP Output Guardrails in Code Mode - Nested tool results in code mode are logged only after output guardrails run, so blocked or redacted text no longer reaches the model through the execution log, and error results go through the plugin pipeline too
* MCP Agent Loop Keeps Earlier Turns - Auto-executed tool loops now return content and reasoning from every turn, not only the last, and follow-up turns reuse the route turn 1 was served on instead of re-running routing and fallbacks
* MCP OAuth and Client Fixes - POST /api/mcp/client/{id}/reauthorize returns a flow_id and GET /api/oauth/config/{id}/status?flow_id= reports the live flow, so the consent popup no longer closes on the first poll. OAuth2 state, scope and client_name columns are text, so long values no longer fail with server_error on Postgres. Switching a token exchange client ID or secret to an env./vault. reference is saved instead of keeping the old plaintext. A client that has not finished admin authorization stays in pending_verification after being enabled, a rejected identity token in token exchange is reported as rejected rather than missing, and deleting or updating an unknown MCP client returns 404
* Implicit Prompt Caching for gpt-5.6+ Now Takes Effect - v2.2.6 announced implicit prompt caching for gpt-5.6+, but requests carrying cache_control markers (Claude Code on /anthropic/v1/messages among them) to OpenAI, Azure, Bedrock and Bedrock Mantle were still switched to prompt_cache_options.mode: "explicit", which re-wrote the whole conversation at the cache-write rate every turn. They now stay in implicit mode, with the 20-message lookback. Markers still become prompt_cache_breakpoint, capped at three in implicit mode and four when the caller sets explicit mode
