---
title: "v2.0.0: 🐙 Closed GitHub Issues (cont. 6)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐙 Closed GitHub Issues (cont. 6)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-13.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-15.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐙 Closed GitHub Issues (cont. 6).

## 🐙 Closed GitHub Issues (cont. 6)

* feat: rerank: RerankDocument.Data for structured documents, RerankResult.ID, RerankParameters.NextToken, ReturnDocuments forwarded to Cohere and Vertex, ToCohereError for Cohere-shaped errors, /genai/v1/rank served cross-provider via x-model-provider, cross-provider responses converted back to the caller's wire shape with ToBedrockRerankResponse, ToCohereRerankResponse and ToVertexRankResponse, and rerank cost accounting for Bedrock and Cohere
* feat: datasheet-backed compatibility flows: Anthropic, Bedrock, Cohere and Gemini request shaping (adaptive-only thinking, adaptive thinking, native effort, disable-reasoning, mid-conversation system turns, computer-use and text-editor tool generations, default max output tokens, tool validation, thinking-budget zeroing) is resolved through schemas.ResolveModelCaps instead of hardcoded model-name checks
* feat: Gemini 3 per-model thinkingLevel support table (geminiThinkingLevelSupport) with clampThinkingLevel snapping requested levels to the nearest rung (ties break upward) and lowestThinkingLevel for reasoning_effort: "none", so setThinkingBudgetZeroIfSupported sets the floor level on Gemini 3+ instead of zeroing thinkingBudget

## 🐙 Closed GitHub Issues (cont. 7)

* feat: Bifrost overhead latency accounting: upstream_latency and overhead_latency on BifrostResponseExtraFields (PopulateOverheadLatency, BifrostContextKeyRequestStartTime, populateLatencyExtraFields so logging plugins see both at hook time); per-phase overhead spans across the request pipeline (queue-wait, attribute-population, convertor, request-marshal, response-parse, handle-setup, pipeline-pre, pipeline-post, worker-setup, key-pool, Bedrock request-sign and credentials-fetch, response-finalize) with StampWorkerHandoff on ChannelMessage.sentAt; lock-free stream overhead accumulators for per-chunk parse, conversion and backpressure installed via ResetStreamOverhead, StampStreamTransport for the outbound marshal and client-write time, and defaultSSEDataReader.ReadDataLine attributing socket reads to upstream; and IsOverheadBreakdownSpan, WithoutOverheadBreakdownSpans and the OverheadSpanConsumer interface so breakdown spans stay out of connectors that do not opt in
* feat: input/output/additional cost split (BifrostCost) on inference usages, extended to speech, transcription and OCR usages
* feat: Notification, NotificationInput, NotificationSeverity, NotificationAudience and the NotificationPublisher function type for the dashboard notification center
* feat: BifrostContextKeySkipModelCheck short-circuits the virtual key model allowlist for evaluate-only requests such as /inspect while keeping every other governance rule
* feat: HarnessSessionHeaders and MaxSessionIDLength so Claude Code, Codex CLI and OpenCode session headers can fall back into the session ID
* feat: RedactSensitiveHeaders, with IsSensitiveHeader extended to Cloudflare Access (cf-access-*), AWS ALB OIDC (x-amzn-oidc-*) and generic jwt/assertion headers
