---
title: "AWS SageMaker"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sagemaker.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS SageMaker."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sagemaker-2.md
---

# AWS SageMaker

> Source: https://docs.getbifrost.ai/providers/supported-providers/sagemaker.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS SageMaker.

> AWS SageMaker provider - route chat and Responses requests to your own SageMaker real-time endpoints through their OpenAI-compatible route, with AWS credentials or a pre-minted bearer token

## Overview

The SageMaker provider (sagemaker) sends requests to models you host on SageMaker real-time endpoints. Chat requests go to the endpoint's OpenAI-compatible route (/openai/v1/chat/completions), so vLLM, SGLang, LMI and llama.cpp containers work behind Bifrost without a custom adapter.

Bifrost signs every request itself. It mints the SageMaker bearer token from your AWS credentials and caches it, or it sends a pre-minted token you supply.

For containers that do not speak the OpenAI format (TEI, LMI's native format, custom images), use the [SageMaker passthrough](by-subject/bifrost/integrations/bifrost-integrations-passthrough.md) route instead. It forwards raw InvokeEndpoint calls.

### Supported Operations

| Operation | Supported | Notes |
| - | - | - |
| Chat Completions (+ streaming) | ✅ | Streams accept both SSE (vLLM, SGLang, llama.cpp) and JSON lines (LMI) |
| Responses API (+ streaming) | ✅ | Bifrost converts it to chat, because SageMaker routes only chat/completions |
| List models | ✅ | Lists the key's InService endpoints (see Listing models) |
| Passthrough (+ streaming) | ✅ | Through /sagemaker_passthrough; requires AWS credentials |
| Text completion, embeddings, images, audio, rerank, files, batch | ❌ | SageMaker's /openai/v1 route answers 404 for these |

## Model IDs

A SageMaker model id names the endpoint, not the model inside it:

```text theme={null}
sagemaker/[region/]endpoint-name[/inference-component-name]
```

| Example | Meaning |
| - | - |
| sagemaker/my-qwen-endpoint | Endpoint in the key's region |
| sagemaker/us-west-2/my-qwen-endpoint | Endpoint in us-west-2, whatever region the key has |
| sagemaker/my-endpoint/my-component | An inference component on a multi-model endpoint |
| sagemaker/eu-west-1/my-endpoint/my-component | Both a region and an inference component |

* Endpoint and inference-component names follow SageMaker's naming rules: up to 63 letters, digits and hyphens, starting and ending with a letter or digit. Bifrost rejects any other id with a configuration error before calling AWS.
* Region precedence: the model id prefix wins, then the region on a [model alias](by-subject/bifrost/providers/bifrost-providers-aliasing-models.md), then the key's region. There is no default region, because endpoints are regional.
* The model field in the body sent to the container is always empty. SageMaker routes by URL, and vLLM rejects an endpoint name in model but accepts an empty one.

Use models on the key to restrict which endpoints a key can reach, and [aliases](by-subject/bifrost/providers/bifrost-providers-aliasing-models.md) to give an endpoint a friendlier name.
