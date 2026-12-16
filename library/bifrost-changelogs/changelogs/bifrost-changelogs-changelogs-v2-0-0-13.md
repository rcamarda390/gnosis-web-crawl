---
title: "v2.0.0: 🐙 Closed GitHub Issues (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐙 Closed GitHub Issues (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-12.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-14.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐙 Closed GitHub Issues (cont. 4).

## 🐙 Closed GitHub Issues (cont. 4)

* fix: forward OpenCode Responses requests directly to /v1/responses [@mohammadrezwankhan](https://github.com/mohammadrezwankhan)
* feat: add the VideoEdit operation with BifrostVideoEditRequest, VideoEditInput and VideoEditParameters for prompt-driven edits, upscaling and background removal on an existing video supplied as bytes, a URL or a provider video ID; implemented for OpenAI (/v1/videos/edits) and Runware (videoInference, upscale, removeBackground), with the model optional when the source is a video ID and the prompt optional for asset-driven task types
* feat: batch accounting: MergeBifrostLLMUsage promoted to schemas, Endpoint on BifrostBatchResultsResponse, BatchResultItem.Failed(), BatchRequestCountsFromResults, BatchRequestCounts.IsZero(), raw-JSON Gemini batch result parsing and custom_id validation in ConvertRequestsToJSONL; the settlement engine (AccountBatchResults with runner-ID ownership fencing, idempotent aggregate log writes and governance reporting) and a sweeper that polls due jobs with capped, jittered backoff; aggregate log entries carry a bifrost/<version> user agent via BifrostContextKeyRuntimeVersion (thanks [@SahilChoudhary22](https://github.com/SahilChoudhary22)!)
* feat: Claude-on-Vertex batch support: ToVertexBatchCreateRequest resolves Anthropic families to publishers/anthropic/models/..., vertexConvertRequestsToJSONL emits Claude-on-Vertex instances, custom_id round-trips through batchResultsByKey, and GeminiBatchGenerateContentRequest keeps tools, toolConfig, cachedContent, labels and the display name
* feat: add HTTPTransportPreAuthHook to the HTTPTransportPlugin interface, a phase that runs before transport authentication; HTTPTransportPreHook now runs after it
  > [!WARNING]
  >

## 🐙 Closed GitHub Issues (cont. 5)

  > Breaking for plugin authors: Go plugins implementing HTTPTransportPlugin must add HTTPTransportPreAuthHook (.so plugins that predate it are skipped for that phase), and any plugin that injected a credential such as x-bf-vk or Authorization from HTTPTransportPreHook must move that work to HTTPTransportPreAuthHook, since the pre-hook no longer runs before auth.
* feat: add semaphore_size and inject_timeout to PluginConfig so observability Inject calls are context-bounded per plugin
* feat: Runware provider expansion: chat completions, streaming and Responses through its OpenAI-compatible /v1/chat/completions endpoint (Responses muxed via ToChatRequest()), ListModels sweeping the curated modelSearch catalog with the AIR as the model ID, image upscale via /v1/images/edits (type=upscale) and image-to-3D via /v1/videos (type=3d), a shared settings extra-param coercion for multipart and JSON callers, prompt-optional asset-driven operations, and input handling for edit, upscale and video task shapes
* feat: OpenAI ultrafast service tier: BifrostServiceTierUltrafast, capability-gated forwarding via serviceTierForModel on chat, Responses and compaction, and ultrafast preserved through WithDefaults
* feat: JSON bodies on /v1/images/edits: ImageInput accepts a bare string or { "url", "image" }, typed extra params reach providers with their real types, and images is a known field
* feat: EmbeddingData.EncodingFormat with typed int8, uint8, binary, ubinary and base64 vectors; Bedrock Titan V2 embeddingTypes and Cohere embedding_types on Converse, native invoke and LangChain BedrockEmbeddings compatibility
