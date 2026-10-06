---
title: "Overview: Supported Features"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/bedrock-sdk/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Supported Features."
relates_to: ["bifrost-integrations-bedrock-sdk-overview", "bifrost-integrations-bedrock-sdk-overview-2"]
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/bedrock-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Supported Features.

## Supported Features

The Bedrock integration currently supports:

* **Converse** API (`/bedrock/model/{modelId}/converse`) for text/chat-style workloads
* **Invoke** API (`/bedrock/model/{modelId}/invoke`) for model-specific text completion workloads
* **Streaming** via `converse_stream` and `invoke_model_with_response_stream`
* **Tools** via `toolConfig`, `toolUse`, and `toolResult` inside Converse requests
* **Image and multimodal** responses where supported by the underlying Bedrock model
* All Bifrost core features that apply to these flows (governance, load balancing, semantic cache, observability, etc.)

***

## Next Steps

* **[Files and Batch API](./files-and-batch)** - S3-based file operations and batch processing
* **[What is an integration?](../what-is-an-integration)** - Core integration concepts
* **[Configuration](../../quickstart/gateway/provider-configuration)** - Bedrock provider setup and API key management
* **[Core Features](../../features/)** - Governance, semantic caching, and more

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
