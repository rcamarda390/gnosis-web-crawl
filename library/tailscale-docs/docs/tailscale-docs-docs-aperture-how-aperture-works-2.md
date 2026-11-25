---
title: "How Aperture works: Request routing by model"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/how-aperture-works.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use How Aperture works: Request routing by model."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-how-aperture-works.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-how-aperture-works-3.md
---

# How Aperture works

> Source: https://tailscale.com/docs/aperture/how-aperture-works.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Aperture works: Request routing by model.

## Request routing by model

When a request arrives, Aperture extracts the model name from the request body (for example, claude-sonnet-5-5 or gpt-5.5). If the name matches a configured [model alias][docs-aperture-model-aliases], Aperture resolves it to a concrete destination before checking access and selecting a provider. The gateway checks the user's access and selects a provider that serves the model and supports the incoming API format. It forwards the request with the credentials selected by the provider's authentication configuration.

From the client's perspective, the proxy appears as if it were the LLM provider itself. Clients connect to the proxy URL and send standard API requests. The proxy handles the routing transparently.

Both legs of the connection are encrypted: clients reach Aperture over the tailnet using Tailscale encryption, and Aperture connects to upstream providers over TLS.

The following table summarizes API formats and example endpoints. For provider and client inventories and setup paths, refer to [Supported providers and clients][docs-aperture-provider-compatibility]. For compatibility flags, refer to [Provider configuration][docs-provider-flags].

## Request routing by model (cont. 1)

| Format                           | Endpoint                                                                               | Example providers                                   |
| :------------------------------- | :------------------------------------------------------------------------------------- | :-------------------------------------------------- |
| OpenAI Chat Completions          | POST /v1/chat/completions                                                            | OpenAI, OpenRouter, and OpenAI-compatible providers |
| OpenAI Responses                 | POST /v1/responses                                                                   | OpenAI                                              |
| Anthropic Messages               | POST /v1/messages                                                                    | Anthropic                                           |
| Gemini                           | POST /v1beta/models/{model}:generateContent                                          | Google                                              |
| Amazon Bedrock                   | POST /bedrock/model/{model}/invoke                                                   | Amazon Bedrock                                      |
| Gemini Enterprise Agent Platform | POST /v1/projects/{project}/locations/{region}/publishers/{publisher}/models/{model} | Gemini Enterprise Agent Platform                    |
