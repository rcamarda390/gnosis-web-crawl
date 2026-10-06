---
title: "Overview"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/anthropic-sdk/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview."
relates_to: ["bifrost-integrations-anthropic-sdk-overview-2"]
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/anthropic-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview.

> Use Bifrost as a drop-in replacement for Anthropic API with full compatibility and enhanced features.

## Overview

Bifrost provides complete Anthropic API compatibility through protocol adaptation. The integration handles request transformation, response normalization, and error mapping between Anthropic's Messages API specification and Bifrost's internal processing pipeline.

This integration enables you to utilize Bifrost's features like governance, load balancing, semantic caching, multi-provider support, and more, all while preserving your existing Anthropic SDK-based architecture.

**Endpoint:** `/anthropic`

<Note>
  **Enabling the beta header**: Anthropic frequently uses the `anthropic-beta` header to gate access to new features.
  Clients like Vercels AI SDK use these. Bifrost will block unrecognized headers by default for security purposes.
  To enable the beta header for full compatability, add `anthropic-beta` to the AllowList under Settings -> Client Settings in the UI.
</Note>

***

## Setup

<Tabs group="anthropic-sdk">
  <Tab title="Python">
    ```python {5} theme={null}
    import anthropic

    # Configure client to use Bifrost
    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )

    # Make requests as usual
    response = client.messages.create(
        model="claude-3-sonnet-20240229",
        max_tokens=1000,
        messages=[{"role": "user", "content": "Hello!"}]
    )

    print(response.content[0].text)
    ```
  </Tab>

  <Tab title="JavaScript">
    ```javascript {5} theme={null}
    import Anthropic from "@anthropic-ai/sdk";

    // Configure client to use Bifrost
    const anthropic = new Anthropic({
      baseURL: "http://localhost:8080/anthropic",
      apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
    });

    // Make requests as usual
    const response = await anthropic.messages.create({
      model: "claude-3-sonnet-20240229",
      max_tokens: 1000,
      messages: [{ role: "user", content: "Hello!" }],
    });

    console.log(response.content[0].text);
    ```
  </Tab>
</Tabs>

***

## Provider/Model Usage Examples

Use multiple providers through the same Anthropic SDK format by prefixing model names with the provider:

<Tabs group="anthropic-sdk">
  <Tab title="Python">
    ```python theme={null}
    import anthropic

    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )

    # Anthropic models (default)
    anthropic_response = client.messages.create(
        model="claude-3-sonnet-20240229",
        max_tokens=1000,
        messages=[{"role": "user", "content": "Hello from Claude!"}]
    )

    # OpenAI models via Anthropic SDK format
    openai_response = client.messages.create(
        model="openai/gpt-4o-mini",
        max_tokens=1000,
        messages=[{"role": "user", "content": "Hello from OpenAI!"}]
    )

    # Google Vertex models via Anthropic SDK format
    vertex_response = client.messages.create(
        model="vertex/gemini-pro",
        max_tokens=1000,
        messages=[{"role": "user", "content": "Hello from Gemini!"}]
    )

    # Azure models
    azure_response = client.messages.create(
        model="azure/gpt-4o",
        max_tokens=1000,
        messages=[{"role": "user", "content": "Hello from Azure!"}]
    )

    # Local Ollama models
    ollama_response = client.messages.create(
        model="ollama/llama3.1:8b",
        max_tokens=1000,
        messages=[{"role": "user", "content": "Hello from Ollama!"}]
    )
    ```
  </Tab>
