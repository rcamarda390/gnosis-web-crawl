---
title: "v2.3.0: ✨ Features (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-4.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 3).

## ✨ Features (cont. 3)

* Provider-Injected MCP Tools - A provider can carry injected_tools, a list of {name, mcp_client_name, tool_name} entries. Bifrost adds each MCP tool to every chat and Responses request for that provider (past client and request tool filters), runs it server side when the model calls it (non-streaming, streaming chat, streaming Responses and the Anthropic passthrough path), and returns only the final answer with usage summed across turns. An entry named web_search replaces any native web search the client sends; any other name replaces a client tool of the same name. Configure it in the provider's new Tools tab, the provider API or config.json. Depth is capped by mcp_agent_depth
* OAuth-Minted Keys for OpenAI-Compatible Providers - Keys on openai and on custom providers with an openai base can set oauth_key_config instead of a static value. Bifrost mints a bearer from the token endpoint with the client_credentials grant (HTTP Basic or auth_style: "body") or the jwt_bearer grant (RFC 7523, RSA/EC signed assertions), caches it per credential, refreshes it a minute before expiry and backs off on rejected credentials. A non-empty value always wins. Available in the API, config.json, Helm and a new "OAuth (minted token)" tab in the key form. Databricks OAuth M2M and GitHub Copilot now mint through the same shared token cache, so a rejected Databricks service principal is backed off instead of hitting the token endpoint on every request

## ✨ Features (cont. 4)

* Decisions API in OpenAI Shape - POST /v1/decisions now takes input (text, messages with image parts, or structured data) and an ordered questions list, each with type (predicate, choice, score), optional name, instructions, criteria, choices or levels, plus safety_identifier. Answers come back as a list in question order, with Laya answer fields, response routing and state/truncation usage fields passed through. New /openai/v1/decisions and /openai/decisions routes (also under /langchain, /litellm, /pydanticai) accept the OpenAI SDK's native request; an OpenAI-based provider's body is relayed unchanged and others are rebuilt into OpenAI's response shape
* Native Decision Models on More Providers - /v1/decisions now reaches native decision endpoints on OpenAI (gpt-6-luna), Perplexity (pplx-decider-*), Ollama (local System One models nimble, tev1, clef, clef-flash, laya on /v1/systemone, with keep_alive and base64 images) and OpenRouter (TypeSafe Jev models and any model the datasheet marks supports_decisions, listed live with response headers forwarded). These providers returned unsupported_operation before (thanks [@hcavarsan](https://github.com/hcavarsan)!)
* Decision Emulation Is Opt-In - Decision requests to a model with no native decisions endpoint are no longer emulated through the model's Responses API by default. They return unsupported_operation with a message naming the model and convert_decision_to_responses. Enable emulation with the new compat setting convert_decision_to_responses (UI: Compatibility, "Emulate Decisions API on non-decision models") or per request with x-bf-compat: ["convert_decision_to_responses"]
