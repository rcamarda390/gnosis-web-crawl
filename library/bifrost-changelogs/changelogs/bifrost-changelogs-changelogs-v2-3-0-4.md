---
title: "v2.3.0: ✨ Features (cont. 5)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 5)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-3.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-5.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 5).

## ✨ Features (cont. 5)

* TypeSafe as a Custom Provider Base - Custom providers can use base_provider_type: "typesafe", so a second TypeSafe-compatible endpoint (for example self-hosted Laya or Nimble) runs with its own keys, name, allowed_requests and request_path_overrides for decisions and list_models, with keyless listing. The dashboard offers TypeSafe as a base format and adds a Decisions toggle to allowed requests
* Decision Pricing Rates - New datasheet and override fields input_cost_per_token_decisions and output_cost_per_token_decisions price decisions served natively by chat-row models such as gpt-6-luna; rows without them fall back to the normal token rates. Decision requests on variable-price models no longer bill a negative cost
* Complexity Router Decision-Model Classifier - The complexity router can now classify with a decision model (TypeSafe Jev by default; Laya, Nimble, Clef and OpenAI decision models such as gpt-6-luna also work), as the primary classifier or as the semantic classifier's fallback. Only user turns are sent (previous_message_count, timeout), per-tier guidance (definition, signals, examples) can be edited with shipped defaults returned as jev_defaults on the status endpoint, and decision calls are billed under the routing cost with a RequestType. GET /api/models?decisions=true lists only models that serve decisions natively, decisions is a request type in pricing overrides and routing CEL rules, decision logs show their questions, and the LLM fallback classifier no longer sends temperature: 0. The dashboard has a stepped classifier setup and settings sheets

## ✨ Features (cont. 6)

* Durable Queue Framework - New framework/queue package: a durable queue with consumer groups, at-least-once delivery, per-key ordering, retries, dead-lettering and lease heartbeats. Backends: in-memory, and a logstore type that keeps queue tables in the logs database on SQLite (single process), Postgres (multi-instance, SKIP LOCKED claims, LISTEN/NOTIFY wakeups) and ClickHouse. Available to framework consumers; the gateway does not use it yet
* Multimodal Embeddings - /v1/embeddings input now accepts content parts (text, image, audio, video, file, tokens) and per-item params overrides, served by Cohere, Gemini (including :batchEmbedContents) and Vertex (including gs:// URIs, multimodalembedding@001 video segments and embedContentConfig.documentOcr/audioTrackExtraction). Bedrock gains Nova multimodal (amazon.nova-2-multimodal-embeddings-v1:0) and Titan multimodal (amazon.titan-embed-image-v1) embeddings, encoding_format maps to Cohere embedding_types, and Parasail serves embeddings. OpenAI-compatible providers get only encoding_format and dimensions (Mistral no longer returns 422 on task_type), and the semantic cache hashes task_type, title and auto_truncate. Embedding inputs are stored in a new embedding_input log column and shown in the log view
* Shell, apply\_patch and Programmatic Tool Callers - The Responses API now supports OpenAI's shell tool with shell_call/shell_call_output items (streaming included) and the apply_patch tool with apply_patch_call/apply_patch_call_output items and diff stream events. allowed_callers is translated between OpenAI's programmatic and Anthropic's versioned code_execution_* callers on chat and Responses. Gemini executableCode/codeExecutionResult parts map to code_interpreter_call items, and code_interpreter reaches Gemini as codeExecution. Shell, code interpreter, image generation and computer tools are dropped for Bedrock and Bedrock Mantle, and the semantic cache treats shell_call and apply_patch_call as tool calls
