---
title: "AWS Bedrock"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-2.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock.

> AWS Bedrock API conversion guide - model families, parameter mapping, message handling, reasoning/thinking, tool conversion, and AWS authentication

## Overview

AWS Bedrock supports multiple model families (Claude, Nova, Mistral, Llama, Cohere, Titan) with significant structural differences from OpenAI's format. Bifrost performs extensive conversion including:

* Model family detection - Automatic routing based on model ID to handle family-specific parameters
* Parameter renaming - e.g., max_completion_tokens → maxTokens, stop → stopSequences
* Reasoning transformation - reasoning parameters mapped to model-specific thinking/reasoning structures (Anthropic, Nova)
* Tool restructuring - Function definitions converted to Bedrock's ToolConfig format
* Message conversion - System message extraction, tool message grouping, image format adaptation (base64 only)
* AWS authentication - Automatic SigV4 request signing with credential chain support
* Structured output - response_format sent natively as Converse outputConfig.textFormat on supported models, otherwise as a synthetic tool
* Service tier & guardrails - Support for Bedrock-specific performance and safety configurations

## Model Family Support

| Family | Chat | Responses | Text | Embeddings | Image Generation | Image Edit | Image Variation |
| - | - | - | - | - | - | - | - |
| Claude (Anthropic) | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Nova (Anthropic) | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ✅ |
| Mistral | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Llama | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Cohere | ✅ | ✅ | ❌ | ✅ | ❌ | ❌ | ❌ |
| Titan | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ |
| Stability AI | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | ❌ |

## Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | converse |
| Responses API | ✅ | ✅ | converse |
| Text Completions | ✅ | ❌ | invoke |
| Embeddings | ✅ | - | invoke |
| Files | ✅ | - | S3 (via SDK) |
| Batch | ✅ | - | batch |
| List Models | ✅ | - | listFoundationModels |
| Image Generation | ✅ | ❌ | invoke |
| Image Edit | ✅ | ❌ | invoke |
| Image Variation | ✅ | ❌ | invoke |
| Count Tokens | ✅ | - | count-tokens |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Realtime (Nova Sonic) | - | ✅ | invoke-with-bidirectional-stream |

> [!NOTE]
>
> Unsupported Operations (❌): Speech (TTS) and Transcriptions (STT) are not supported by the upstream AWS Bedrock API. These return UnsupportedOperationError.
>
> Limitations: Images must be in base64 or data URI format (remote URLs not supported). Text completion streaming is not supported.

## Setup & Configuration

Bedrock supports both SigV4-based authentication and direct API-key authentication. Four authentication flows are supported - choose the one that matches your deployment environment.

> [!NOTE]
>
> The aliases field (mapping model names to inference profile IDs, ARNs, or
> deployment identifiers) requires v1.5.0-prerelease2 or later. On v1.4.x,
> use deployments inside bedrock_key_config instead - see the [v1.5.0
> Migration
> Guide](https://docs.getbifrost.ai/migration-guides/v1.5.0.md#breaking-change-9-provider-deployments-removed-migrate-to-aliases)
> for details.

## 1. Explicit Credentials

Provide access_key and secret_key directly. Optionally include session_token for temporary credentials.

> [tab] Web UI
>
> AWS Bedrock explicit credentials authentication setup in the Bifrost Web UI showing Access Key, Secret Key, Session Token, and Region fields
>
> 1. Navigate to "Model Providers" → "Configurations" → "AWS Bedrock"
> 2. Click "Add Key" (or edit an existing key)
> 3. Under Authentication Method, select "Explicit Credentials"
> 4. Set Access Key: Your AWS access key ID
> 5. Set Secret Key: Your AWS secret access key
> 6. Set Session Token (Optional): For temporary/assumed credentials
> 7. Set Region: e.g., us-east-1
> 8. Configure Aliases: Map model names to inference profile IDs - see Inference Profiles & ARN Configuration when using inference profiles
> 9. Save
