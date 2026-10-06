---
title: "Overview"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/openai-sdk/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview."
relates_to: ["bifrost-integrations-openai-sdk-overview-2"]
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/openai-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview.

> Use Bifrost as a drop-in replacement for OpenAI API with full compatibility and enhanced features.

## Overview

Bifrost provides complete OpenAI API compatibility through protocol adaptation. The integration handles request transformation, response normalization, and error mapping between OpenAI's API specification and Bifrost's internal processing pipeline.

This integration enables you to utilize Bifrost's features like governance, load balancing, semantic caching, multi-provider support, and more, all while preserving your existing OpenAI SDK-based architecture.

**Endpoint:** `/openai`

***

## Setup

<Tabs group="openai-sdk">
  <Tab title="Python">
    ```python {5} theme={null}
    import openai

    # Configure client to use Bifrost
    client = openai.OpenAI(
        base_url="http://localhost:8080/openai",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )

    # Make requests as usual
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Hello!"}]
    )

    print(response.choices[0].message.content)
    ```
  </Tab>

  <Tab title="JavaScript">
    ```javascript {5} theme={null}
    import OpenAI from "openai";

    // Configure client to use Bifrost
    const openai = new OpenAI({
      baseURL: "http://localhost:8080/openai",
      apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
    });

    // Make requests as usual
    const response = await openai.chat.completions.create({
      model: "gpt-4o-mini",
      messages: [{ role: "user", content: "Hello!" }],
    });

    console.log(response.choices[0].message.content);
    ```
  </Tab>
</Tabs>

***

## Provider/Model Usage Examples

Use multiple providers through the same OpenAI SDK format by prefixing model names with the provider:

<Tabs group="openai-sdk">
  <Tab title="Python">
    ```python theme={null}
    import openai

    client = openai.OpenAI(
        base_url="http://localhost:8080/openai",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )

    # OpenAI models (default)
    openai_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Hello from OpenAI!"}]
    )

    # Anthropic models via OpenAI SDK format
    anthropic_response = client.chat.completions.create(
        model="anthropic/claude-3-sonnet-20240229",
        messages=[{"role": "user", "content": "Hello from Claude!"}]
    )

    # Google Vertex models via OpenAI SDK format
    vertex_response = client.chat.completions.create(
        model="vertex/gemini-pro",
        messages=[{"role": "user", "content": "Hello from Gemini!"}]
    )

    # Azure models
    azure_response = client.chat.completions.create(
        model="azure/gpt-4o",
        messages=[{"role": "user", "content": "Hello from Azure!"}]
    )

    # Local Ollama models
    ollama_response = client.chat.completions.create(
        model="ollama/llama3.1:8b",
        messages=[{"role": "user", "content": "Hello from Ollama!"}]
    )
    ```
  </Tab>
