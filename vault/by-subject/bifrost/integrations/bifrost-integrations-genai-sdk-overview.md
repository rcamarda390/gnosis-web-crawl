---
title: "Overview"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview."
relates_to: ["bifrost-integrations-genai-sdk-overview-2"]
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview.

> Use Bifrost as a drop-in replacement for Google GenAI API with full compatibility and enhanced features.

## Overview

Bifrost provides complete Google GenAI API compatibility through protocol adaptation. The integration handles request transformation, response normalization, and error mapping between Google's GenAI API specification and Bifrost's internal processing pipeline.

This integration enables you to utilize Bifrost's features like governance, load balancing, semantic caching, multi-provider support, and more, all while preserving your existing Google GenAI SDK-based architecture.

**Endpoint:** `/genai`

***

## Setup

<Tabs group="genai-sdk">
  <Tab title="Python">
    ```python {7} theme={null}
    from google import genai
    from google.genai.types import HttpOptions

    # Configure client to use Bifrost
    client = genai.Client(
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        http_options=HttpOptions(base_url="http://localhost:8080/genai")
    )

    # Make requests as usual
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents="Hello!"
    )

    print(response.text)
    ```
  </Tab>

  <Tab title="JavaScript">
    ```javascript {5} theme={null}
    import { GoogleGenerativeAI } from "@google/generative-ai";

    // Configure client to use Bifrost
    // Replace with your actual Bifrost virtual key.
    const genAI = new GoogleGenerativeAI("<YOUR-BIFROST-VIRTUAL-KEY>", {
      baseUrl: "http://localhost:8080/genai", // Keys handled by Bifrost
    });

    // Make requests as usual
    const model = genAI.getGenerativeModel({ model: "gemini-1.5-flash" });
    const response = await model.generateContent("Hello!");

    console.log(response.response.text());
    ```
  </Tab>
</Tabs>

***

## Provider/Model Usage Examples

Use multiple providers through the same GenAI SDK format by prefixing model names with the provider:

<Tabs group="genai-sdk">
  <Tab title="Python">
    ```python theme={null}
    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        http_options=HttpOptions(base_url="http://localhost:8080/genai")
    )

    # Google Vertex models (default)
    vertex_response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents="Hello from Gemini!"
    )

    # OpenAI models via GenAI SDK format
    openai_response = client.models.generate_content(
        model="openai/gpt-4o-mini",
        contents="Hello from OpenAI!"
    )

    # Anthropic models via GenAI SDK format
    anthropic_response = client.models.generate_content(
        model="anthropic/claude-3-sonnet-20240229",
        contents="Hello from Claude!"
    )

    # Azure models
    azure_response = client.models.generate_content(
        model="azure/gpt-4o",
        contents="Hello from Azure!"
    )

    # Local Ollama models
    ollama_response = client.models.generate_content(
        model="ollama/llama3.1:8b",
        contents="Hello from Ollama!"
    )
    ```
  </Tab>
