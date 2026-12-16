---
title: "v2.3.0: ✨ Features (cont. 7)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 7)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-6.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 7).

## ✨ Features (cont. 7)

* Retrieve a Single Model - New GET /v1/models/{model} returns one model's metadata, implemented for OpenAI, Anthropic (with alias resolution), Cohere, Gemini, Mistral and Ollama, with shutdown_date where the provider announces one. Gated by the model_retrieve allowed request and exempt from budgets and rate limits
* xAI Realtime - xAI is now a realtime voice provider on the WebSocket gateway, including client-secret minting through /v1/realtime/client_secrets. Browser clients can authenticate with the xai-client-secret.<token> subprotocol as well as openai-insecure-api-key.<token>; an empty, whitespace-containing or conflicting subprotocol credential returns 400 before the upgrade, and mint requests that carry session settings are rejected (send them with session.update). Responses streaming keeps the provider stop reason from the newest chunk that has one, and the logging plugin marks refusal, content_filter and safety stops as errors of type model_refusal
* Bedrock Passthrough - New /bedrock_passthrough route forwards the three Bedrock operations Bifrost has no native route for: InvokeAgent (streamed as AWS sends it), knowledge-base Retrieve, and ApplyGuardrail. Any other path, method or malformed identifier returns 400. InvokeAgent and Retrieve are SigV4-signed with the key's AWS credentials (an API-key-only key is refused with 400), and AWS status, body and X-Amzn-* headers come back unchanged. Azure prompt_filter_results and per-choice content_filter_results are now passed through on chat responses
* Vertex AI Workload Identity Federation from AWS - Vertex keys can set vertex_key_config.aws_workload_identity (audience, service_account_email, token_lifetime_seconds, aws_region, aws_role_arn) to authenticate from EKS IRSA, Pod Identity, ECS task roles or EC2 instance profiles with no stored GCP or AWS key. gcloud-generated AWS external_account JSON now also resolves AWS credentials through the AWS SDK chain. New "Workload Identity (AWS)" tab in the key form

## ✨ Features (cont. 8)

* Web Search Priced per Request - Provider-hosted web search is now reported as usage.tool_usage.web_search.num_requests (top-level tool_usage on Responses) for Anthropic, Gemini, Perplexity and OpenAI Responses, and billed with the new pricing field web_search_cost_per_request. Existing values are copied over by migration, and datasheet rows still carrying search_context_cost_per_query are read as the new field
* Ignore Provider-Reported Cost - New per-provider ignore_provider_cost setting (UI: provider Pricing tab, default false) discards the usage.cost a provider reports, for providers such as Cortecs that report credits, and prices requests from the model catalog and pricing overrides for logs, budgets, telemetry and streamed totals. The client response keeps the provider's figure
* Compat: Route Reasoning-Only Models to Responses - New compat setting force_reasoning_only_models_to_responses sends chat completion requests with tools to the Responses API when the datasheet marks the model as not supporting reasoning_with_tool_calls, and converts the answer back to chat format, so reasoning is kept instead of turned off. Defaults to true, also available per request through x-bf-compat
* Chat reasoning.mode and reasoning.summary - A chat request carrying reasoning.mode (standard or pro) on OpenAI or Azure is served through the Responses API so pro is honoured; other providers report it as a dropped compat param. Chat requests can also set reasoning.summary (auto, concise, detailed), forwarded when chat is served through the Responses API
* DeepSeek Served Model Tracking - When DeepSeek serves a different model than requested (retired IDs silently upgraded), the served model is recorded as ServerSideFallbackModel for pricing and routing info, and a datasheet server_side_model covers the Anthropic-compatible endpoint, which echoes the requested ID
