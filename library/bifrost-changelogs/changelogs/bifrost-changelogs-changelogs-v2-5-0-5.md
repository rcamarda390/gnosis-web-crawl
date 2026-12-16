---
title: "v2.5.0: 🐙 Closed GitHub Issues (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.5.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.5.0: 🐙 Closed GitHub Issues (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-5-0-6.md
---

# v2.5.0

> Source: https://docs.getbifrost.ai/changelogs/v2.5.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.5.0: 🐙 Closed GitHub Issues (cont. 1).

## 🐙 Closed GitHub Issues (cont. 1)

* feat: mcp - per-user tool discovery: pluggable discovery store, per-caller tools, prompts and resources on the gateway, per-caller connect tool, Refresh tools, and an explicit pending\_verification flag
* feat: mcp - serve MCP Apps tools and ui:// resources on the gateway, keep app-only tools away from models, and accept tools by their upstream names
* feat: mcp - relay input\_required to gateway callers, forward callers' declared capabilities upstream, and log rounds by round\_trip\_id and MCP Apps use
* feat: mcp - dial boot MCP clients in the background
* feat: anthropic - workload identity federation for Anthropic and Anthropic-based keys
* feat: accept SOCKS5 global proxies, trust the global proxy's CA, and always verify targets through a proxy
* feat: record caller IP and user email on LLM, MCP and relay logs; bring relay logging to LLM log parity
* feat: count containers started by OpenAI and Azure code interpreter and hosted shell and by Anthropic code execution on usage.tool_usage.container_sessions, including under previous_response_id and conversation
* feat: openai - keep tool_usage.image_gen on Responses output with the image tool's model, and support prompt cache breakpoint TTL
* feat: gemini - treat the Interactions agent as the model on /genai\_passthrough and name it on poll records
* feat: schemas - raw response formats and raw request/response text rewriters so plugins can edit streamed and passthrough payloads
* fix: anthropic - keep message-level cache\_control on chat messages, and map prompt cache breakpoints to cache\_control for Anthropic and Bedrock (thanks [@Atharva-Kanherkar](https://github.com/Atharva-Kanherkar)!)
* fix: preserve explicitly reported zero token usage (thanks [@Constantine3](https://github.com/Constantine3)!)

## 🐙 Closed GitHub Issues (cont. 2)

* fix: anthropic - Claude Haiku 5.x takes reasoning effort as adaptive thinking plus output\_config.effort, drops sampling params, and Anthropic-based custom providers read their base provider's capabilities (thanks [@macdod](https://github.com/macdod)!)
* fix: anthropic - Responses requests drop empty text blocks instead of failing with a 400 (thanks [@david-choi-querypie](https://github.com/david-choi-querypie)!)
* fix: anthropic - preserve explicit web search and web fetch versions (thanks [@ykakade](https://github.com/ykakade)!)
* fix: anthropic - keep source type on text documents with empty data; drop web\_search and code\_execution for Claude on Bedrock; run Codex's client tool search as the caller's own; replay invalid tool arguments as {}
* fix: responses - merge re-declared additional tools instead of duplicating them after namespace flattening
* fix: openai - keep content on Codex assistant messages with encrypted\_content; keep the name on a function\_call\_output without call\_id
* fix: gemini - keep minted item ids under 64 characters and add ids to non-streamed reasoning items; bedrock mantle replay keeps them
* fix: vllm and sglang - keep unsigned thinking blocks and replayed reasoning content; emit thinking deltas for raw reasoning\_text events
* fix: anthropic - streamed web\_search blocks always carry the query
* fix: bedrock - strip leaked DSML tags from DeepSeek V3.2; omit stopSequences for models that reject it
* fix: databricks - strip the Anthropic-only safeguards param
* fix: github copilot - serve tool search without the rejected beta header
* fix: keep assistant text alongside tool calls when converting chat to Responses messages
* fix: runware - poll the task when a sync request turns async
* fix: multi-key providers - follow-up calls on a stored response, container or video find the key that created it; video list pages across every key
* fix: routing rules fall back when the primary target returns 4xx
