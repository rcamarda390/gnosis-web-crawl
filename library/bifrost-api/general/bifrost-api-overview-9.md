---
title: "Bifrost API overview: Tags"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bifrost API overview: Tags."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-overview.md
  - by-subject/bifrost-api/general/bifrost-api-overview-8.md
---

# Bifrost API overview

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#overview · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bifrost API overview: Tags.

## Tags

- Agent Gateway: Agent registrations, A2A protocol calls, push callbacks, and operation history
- Models: Model listing and information
- Chat Completions: Chat-based text generation
- Text Completions: Text completion generation
- Responses: OpenAI Responses API compatible endpoints
- OCR: Optical character recognition for documents and images
- Rerank: Document reranking by relevance to a query
- Decisions: Structured decisions evaluated against annotated function-tool definitions
- Embeddings: Text embedding generation
- Images: Image generations, editing, and variations
- Videos: Video generation and management
- Audio: Speech synthesis and transcription
- Count Tokens: Token counting utilities
- Batch: Batch processing operations
- Files: File management operations
- Containers: Container management operations
- Async Jobs: Asynchronous job submission and retrieval endpoints
- Realtime: Realtime WebSocket and WebRTC endpoints
- OpenAI Integration: OpenAI-compatible API endpoints (/openai/*)
- Azure Integration: Azure OpenAI integration endpoints
- Anthropic Integration: Anthropic-compatible API endpoints (/anthropic/*)
- GenAI Integration: Google GenAI (Gemini) compatible API endpoints (/genai/*)
- Bedrock Integration: AWS Bedrock compatible API endpoints (/bedrock/*)
- Cohere Integration: Cohere compatible API endpoints (/cohere/*)
- Typesafe Integration: Typesafe compatible API endpoints (/typesafe/*)
- LiteLLM Integration: LiteLLM proxy endpoints with multi-provider support (/litellm/*)
- LangChain Integration: LangChain compatible endpoints with multi-provider support (/langchain/*)
- PydanticAI Integration: PydanticAI compatible endpoints with multi-provider support (/pydanticai/*)
- Health: Health check endpoints
- Configuration: Configuration management endpoints
- Session: Session and authentication endpoints
- Providers: Provider management endpoints
- Plugins: Plugin management endpoints
- MCP: Model Context Protocol endpoints

## Tags (cont. 1)

- Governance: Virtual keys, teams, and customers management
- Routing: Routing rules and complexity analyzer configuration
- Logging: Log search and management endpoints
- Cache: Cache management endpoints
- Vault: Vault secret management endpoints
- Skills: Skills Repository management, marketplace, and download endpoints
- Audit Logs: CADF-compliant audit log search, export, and signature verification endpoints
- Webhooks: Webhook endpoint management and signed async-job delivery history
- Notifications: Role-targeted dashboard notifications, delivered over the dashboard WebSocket
- News Feeds: RSS and Atom news sources shown in the News tab of the dashboard notification tray
- Background Jobs: Status, progress and cancellation of durable background jobs (cost recalculation, Warp log indexing, and others)
- Warp: Configuration for Warp, the dashboard agent that answers questions about the deployment's own telemetry
- Relays: Relays to non-LLM HTTP APIs - endpoint management, usage preview, Relay Logs and the /relay data plane
