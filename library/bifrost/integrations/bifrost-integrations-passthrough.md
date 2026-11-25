---
title: "Passthrough"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/passthrough.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Passthrough."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough-2.md
---

# Passthrough

> Source: https://docs.getbifrost.ai/integrations/passthrough.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Passthrough.

> Forward provider-native requests through Bifrost with full core pipeline processing, including logs and observability.

## Overview

Passthrough integrations let you call provider-native API paths and payloads through Bifrost without route-level request/response conversion.

When you use passthrough endpoints, the request still flows through Bifrost core logic. You keep Bifrost features such as logging and observability while sending provider-native paths and bodies.

## Endpoints

* /openai_passthrough
  Default provider: openai
* /anthropic_passthrough
  Default provider: anthropic
* /azure_passthrough
  Default provider: azure
* /genai_passthrough
  Default provider: gemini (with automatic Vertex detection for clients configured to use Vertex)
* /bedrock_passthrough
  Default provider: bedrock (restricted to three operations, see Bedrock Passthrough)
* /sagemaker_passthrough
  Default provider: sagemaker (restricted to endpoint invocations, see SageMaker Passthrough)

## How It Works

1. Send your request to a passthrough endpoint (OpenAI, Anthropic, Azure, GenAI, Bedrock, or SageMaker passthrough).
2. The integration strips the passthrough prefix and forwards the remaining provider-native path/body.
3. Bifrost picks the provider key. Client-supplied provider credentials (authorization, api-key, x-api-key, x-goog-api-key) are stripped from the request, and Bifrost selects a key from its own key config for the resolved provider and model.
4. Bifrost handles provider execution through core inference and plugin pipelines.
5. Response status, headers, and body are returned as passthrough output (for both stream and non-stream requests).

> [!WARNING]
>
> Authenticate to Bifrost with your Bifrost virtual key, not your provider API key. Passthrough is not a credential proxy — provider keys in the incoming request are never forwarded upstream. Bifrost always injects the key it selects from its configured keys.

> [!NOTE]
>
> When the URL path names a model (for example models/{model} or a deployment path), Bifrost uses that model. Otherwise, for JSON bodies, it reads the model from the top-level model key, the same key the provider reads. Virtual-key model restrictions apply to whichever model was resolved. A JSON body must carry that key at most once, spelled exactly model (lowercase), with a string value; a body that repeats it (in any letter case), spells it differently, gives it a non-string value, or is not valid JSON while sent as application/json is rejected with 400. Bodies without a model key and multipart bodies are unaffected.

> [!NOTE]
>
> Claude Code OAuth sign-in (Authorization: Bearer sk-ant-oat…) is handled separately on the regular /anthropic route, where Bifrost forwards the caller's token instead of selecting a key. Point Claude Code there — no passthrough endpoint needed. See [Claude Code authentication](by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md).

## OpenAI Passthrough

* Uses openai as the default provider.

## Anthropic Passthrough

* Uses anthropic as the default provider.

## Azure Passthrough

* Uses azure as the default provider.
* Requires an Azure key with endpoint configured.
* api-version handling varies by route:
  * /openai/deployments/ routes: if the caller omits api-version, Bifrost injects a default (2025-04-01-preview). Pass your own api-version to override — for example, to pin to a GA version or use a specific preview version.
