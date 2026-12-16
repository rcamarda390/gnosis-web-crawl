---
title: "v2.6.0: ✨ Features (cont. 5)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0: ✨ Features (cont. 5)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-3.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-5.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0: ✨ Features (cont. 5).

## ✨ Features (cont. 5)

* opencode Sessions - Requests from opencode carry a stable x-opencode-session header per virtual key, resolved from the client's headers (thanks [@sstreichan](https://github.com/sstreichan)!)
* Agent Tracing and Log Previews - Agent traces are easier to follow, and log rows for agent-loop requests preview the latest tool call or tool result instead of a blank message
* Anthropic Thinking Block Binding - thinking.block_binding is forwarded to the Claude API with its beta header
* Fable 5.2 Fast Mode on Vertex - "speed": "fast" is sent to Vertex for claude-fable-5-2
* Databricks Scoped OAuth Secrets - Databricks service principals whose OAuth secret is limited to specific scopes work without configuration: Bifrost retries the token request with the scopes its routes need, and a scope 403 is reported as the provider's own message
* Virtual MCPs on Virtual Keys - The virtual key details sheet lists the Virtual MCPs assigned to the key
* FIPS-Approved Key Derivation - In FIPS 140-3 mode, the encryption data key is derived with PBKDF2-HMAC-SHA-256 and passwords are hashed with PBKDF2-HMAC-SHA-256. Standard builds keep writing the earlier formats, and both formats stay readable, so a rolling deploy is safe

## 🐞 Fixed

* Mid-Conversation System Reminders - Claude Code's trailing system reminder now keeps one form (native or <system-reminder>) across turns, decided from the messages actually sent. On Bedrock InvokeModel the changing form had invalidated the prompt cache every turn, cutting cached input and raising cost. The <system-reminder> envelope also drops its trailing newline, and the cache breakpoint stays on the marked block. Native placement is now controlled by the supports_native_mid_conversation_system datasheet field
* Vertex Prompt Cache Misses - Vertex Claude request bodies always end with tools, system, messages, so turn-to-turn cache reads no longer miss when a client sends messages first
* Cached Tokens Counted Twice - Anthropic streaming usage, on chat and Responses streams and on the passthrough route, counts each cached prompt token once, including upstreams such as kimi-code that report the cache split on message_delta (thanks [@is911](https://github.com/is911) and [@wangkanai](https://github.com/wangkanai)!)
* Prompt Cache on Aliases - Prompt cache auto-injection checks an alias's canonical model, so Bedrock application inference profile aliases for Claude get cache markers (thanks [@bardrop](https://github.com/bardrop)!)
* prompt\_cache\_options - prompt_cache_options reaches only the models that accept it, instead of failing requests to other providers
* Anthropic Deferred Web Search - A deferred web search is replayed without a made-up web_search_tool_result, and its late result stays in the next assistant message on replay, Responses and streams, so neither the continuation nor later turns 400
* Anthropic MCP History on Chat Providers - Messages requests whose history holds mcp_tool_use / mcp_tool_result or server-tool blocks no longer send a roleless message to OpenAI-compatible providers, and Responses items with no chat equivalent are dropped on the Responses-to-Chat fallback (thanks [@1AbdullahButt](https://github.com/1AbdullahButt)!)
