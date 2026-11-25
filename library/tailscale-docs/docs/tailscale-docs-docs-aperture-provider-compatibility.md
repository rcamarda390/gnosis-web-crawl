---
title: "Provider configuration"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/provider-compatibility.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Provider configuration."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-provider-compatibility-2.md
---

# Provider configuration

> Source: https://tailscale.com/docs/aperture/provider-compatibility.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider configuration.

Last validated Sep 29, 2026

Use this reference for provider compatibility flags, authorization, and cost estimates in Aperture.

For provider API formats, setup links, and requirements, refer to the [provider matrix][docs-provider-matrix] in Supported providers and clients.

For client API formats and setup requirements, refer to [clients and agent harnesses][docs-client-matrix].

For compatibility restrictions and generic integrations, refer to [limitations][docs-compatibility-limitations] and [other providers and clients][docs-other-integrations].

## Compatibility flags

The compatibility object in a provider configuration specifies which API formats the provider supports. These flags determine which endpoints Aperture exposes for the provider's models.

| Flag                      | Type    | Default                               | Description                                                                                    |
| ------------------------- | ------- | ------------------------------------- | ---------------------------------------------------------------------------------------------- |
| openai_chat             | boolean | true unless another flag is enabled | Supports /v1/chat/completions. Set explicitly to retain or disable it alongside other flags. |
| openai_responses        | boolean | false                               | Supports /v1/responses                                                                       |
| anthropic_messages      | boolean | false                               | Supports /v1/messages                                                                        |
| gemini_generate_content | boolean | false                               | Supports the direct Gemini API (generativelanguage.googleapis.com)                           |
| bedrock_model_invoke    | boolean | false                               | Supports Amazon Bedrock InvokeModel. Request format depends on the model family.               |
| google_generate_content | boolean | false                               | Supports Gemini Enterprise Agent Platform Gemini format (aiplatform.googleapis.com)          |
| google_raw_predict      | boolean | false                               | Supports Gemini Enterprise Agent Platform raw predict for Anthropic models                     |
| bedrock_converse        | boolean | false                               | Supports Amazon Bedrock Converse API format                                                    |

## Compatibility flags (cont. 1)

Enable a flag for each API format your provider supports. For example, a Gemini Enterprise Agent Platform provider can use separate flags for Gemini and Anthropic models.

If you enable another flag and omit openai_chat, Aperture disables Chat Completions. Set "openai_chat": true to keep it enabled, or "openai_chat": false to disable it explicitly.

## Additional provider fields

Providers also support the optional fields below. Refer to the [Aperture configuration reference][docs-aperture-configuration] for all provider fields.

| Field         | Type    | Default | Description                                                                                                                                            |
| ------------- | ------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| description | string  | ""    | Human-readable description of the provider.                                                                                                            |
| preference  | integer | 0     | Routing priority. Higher values are preferred when multiple providers serve the same model.                                                            |
| disabled    | boolean | false | Excludes the provider from routing and the /v1/models endpoint. Use this field to temporarily disable a provider without removing its configuration. |
