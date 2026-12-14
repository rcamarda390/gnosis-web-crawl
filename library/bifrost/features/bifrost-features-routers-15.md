---
title: "Routers: Session-aware routing"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Session-aware routing."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-14.md
  - by-subject/bifrost/features/bifrost-features-routers-16.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Session-aware routing.

## Session-aware routing

Turn on Session-aware routing to keep an agent conversation on a stable tier that only moves up. The first turn that gets a tier sets the session tier. Later turns can raise it (Simple → Medium → Complex), but an easier turn keeps the higher tier. This avoids model switches that hurt prompt-cache reuse. Once a session reaches Complex, Bifrost stops classifying it.

* Per router. Each router keeps its own session tiers, so the same session can sit at different tiers in two routers.
* Expiry: after 24 hours of inactivity. Each turn resets the clock.
* What is stored: only the tier, under a hashed session ID. No prompts, scores, or history.
* Session ID: x-bf-session-id, or for recognized agents their own header: x-codex-turn-metadata.session_id (Codex) or x-claude-code-session-id (Claude Code). Requests without one are classified on their own.
* Continuations: a turn with no new user text can reuse the session tier, but never sets or raises it. Codex background work (prewarm, compaction, memory) skips session state.
* Claude Code side requests: with CLAUDE_CODE_GATEWAY_HINT_HEADERS=1, Claude Code labels each request with x-claude-code-request-class. Requests labelled compaction or auxiliary never set or raise a tier, whether session-aware routing is on or off, so a turn's tool calls stay on the turn's tier. A compaction, or an auxiliary request that carries the conversation's tools (such as a prompt suggestion), follows the agent's current tier so it can reuse the conversation's prompt cache. An auxiliary request without tools (such as a session title or an auto mode classifier check) is classified on its own text.

> [!NOTE]
>
> Session-aware routing keeps the tier stable, not the provider, key, or prompt-cache entry. To keep a session on one provider and key, use [Session Affinity](by-subject/bifrost/providers/bifrost-providers-session-affinity.md) alongside it.

## Which requests can be classified

A router classifies only requests with user text. The fallbacks use the same extraction, so they cannot classify a request Semantic could not read. Supported:

* Chat Completions and other messages-style requests with text-only user content
* Text Completions requests using prompt
* Responses API requests using text-only input
* Anthropic Messages, Bedrock Converse, and Gemini contents / systemInstruction shapes when they carry text-only user input

A router does not classify:

* Image generation, embeddings, rerank, OCR, audio/speech/transcription, video, or count-tokens requests
* Chat or Responses requests where user content mixes text with image, file, or audio blocks
* Requests that contain only system or developer text and no user text
* Requests in large payload mode, whose body streams to the provider without being parsed. Routers are skipped for them entirely; routing rules still apply.

A router can still take such a request; it keeps its model because there is no tier.
