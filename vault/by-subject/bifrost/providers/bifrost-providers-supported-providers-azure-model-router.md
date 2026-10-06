---
title: "Azure Model Router"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure-model-router.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure Model Router."
relates_to: ["bifrost-providers-supported-providers-azure-model-router-2"]
---

# Azure Model Router

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure-model-router.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure Model Router.

> Use Azure model-router deployments with Bifrost - native Chat Completions support and a custom-provider workaround for Responses

## Overview

Azure model router is an Azure OpenAI deployment family that automatically picks the best underlying model for a request. Bifrost's native Azure provider supports model-router deployments for Chat Completions today.

The Responses API is not yet exposed for model-router deployments through the native Azure provider. Until that lands, you can reach model-router's Responses endpoint directly through your Azure AI Foundry project by configuring **Azure Foundry as a custom provider**, as described below.

<Note>
  This page covers model-router specifically. For general endpoint setup, authentication, aliases, and deployment configuration on the native Azure provider, see the main [Azure provider guide](./azure).
</Note>

### Supported operations

| Operation | Support | Notes |
| - | - | - |
| Chat Completions | ✅ | Native Azure provider or Azure Foundry custom provider |
| Chat Completions (stream) | ✅ | Native Azure provider or Azure Foundry custom provider |
| Responses API | ⚠️ | Requires adding Azure Foundry as a custom-provider |
| Responses API (stream) | ⚠️ | Requires adding Azure Foundry as a custom-provider |

***

## Adding Azure Foundry as a custom provider

Azure AI Foundry projects expose an OpenAI-Responses-API-shaped endpoint (`*.ai.azure.com/api/projects/<project>/openai/v1/responses`) that is distinct from the classic Azure OpenAI resource endpoint (`*.openai.azure.com`) used by the native Azure provider. You can reach it by creating a [custom provider](../custom-providers) named e.g. `azure-foundry` with `base_provider_type: "openai"` and a full-URL [request path override](../custom-providers#request-path-overrides) for the `responses` and `responses_stream` request types. A full URL in `request_path_overrides` bypasses `base_url` entirely, so requests go straight to your Azure AI Foundry project's Responses endpoint.

<Tabs group="config-method">
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-custom-provider.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=a5cd6224d2a5513bacd5f5e9b559d267" alt="Custom Provider Configuration Interface" width="3492" height="2358" data-path="media/ui-custom-provider.png" />

    1. Go to **Providers** in the sidebar and click **Add New Provider**.
    2. Name the provider `azure-foundry` (or similar).
    3. Set **Base Format** to **OpenAI**.
    4. Set **Base URL** to `https://<your-resource>.ai.azure.com/openai`.
    5. Under **Allowed Request Types**, toggle on **Responses** and **Responses Stream**.
    6. Click the settings icon next to each and enter the full Azure AI Foundry Responses URL in **Custom Path or URL**:
       `https://<your-resource>.ai.azure.com/api/projects/<your-project>/openai/v1/responses`
    7. Add your Azure API key and save.
  </Tab>

  <Tab title="API">
    Refer to the API documentation for [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider).
  </Tab>
