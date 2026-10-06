---
title: "Overview: Provider/Model Usage Examples (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/openai-sdk/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Provider/Model Usage Examples (cont. 1)."
relates_to: ["bifrost-integrations-openai-sdk-overview", "bifrost-integrations-openai-sdk-overview-3"]
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/openai-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Provider/Model Usage Examples (cont. 1).

## Provider/Model Usage Examples (cont. 1)

  <Tab title="JavaScript">
    ```javascript theme={null}
    import OpenAI from "openai";

    const openai = new OpenAI({
      baseURL: "http://localhost:8080/openai",
      apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
    });

    // OpenAI models (default)
    const openaiResponse = await openai.chat.completions.create({
      model: "gpt-4o-mini",
      messages: [{ role: "user", content: "Hello from OpenAI!" }],
    });

    // Anthropic models via OpenAI SDK format
    const anthropicResponse = await openai.chat.completions.create({
      model: "anthropic/claude-3-sonnet-20240229",
      messages: [{ role: "user", content: "Hello from Claude!" }],
    });

    // Google Vertex models via OpenAI SDK format
    const vertexResponse = await openai.chat.completions.create({
      model: "vertex/gemini-pro",
      messages: [{ role: "user", content: "Hello from Gemini!" }],
    });

    // Azure models
    const azureResponse = await openai.chat.completions.create({
      model: "azure/gpt-4o",
      messages: [{ role: "user", content: "Hello from Azure!" }],
    });

    // Local Ollama models
    const ollamaResponse = await openai.chat.completions.create({
      model: "ollama/llama3.1:8b",
      messages: [{ role: "user", content: "Hello from Ollama!" }],
    });
    ```
  </Tab>
</Tabs>

***

## Adding Custom Headers

Pass custom headers required by Bifrost plugins (like governance, telemetry, etc.):

<Tabs group="openai-sdk">
  <Tab title="Python">
    ```python theme={null}
    import openai

    # Sending the virtual key through both fields requires dual_credential_conflict_behavior to be set to "prefer_vk".
    client = openai.OpenAI(
        base_url="http://localhost:8080/openai",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        default_headers={
            "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        }
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Hello with custom headers!"}]
    )
    ```
  </Tab>

  <Tab title="JavaScript">
    ```javascript theme={null}
    import OpenAI from "openai";

    // Sending the virtual key through both fields requires dual_credential_conflict_behavior to be set to "prefer_vk".
    const openai = new OpenAI({
      baseURL: "http://localhost:8080/openai",
      apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
      defaultHeaders: {
        "x-bf-vk": "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
      },
    });

    const response = await openai.chat.completions.create({
      model: "gpt-4o-mini",
      messages: [{ role: "user", content: "Hello with custom headers!" }],
    });
    ```
  </Tab>
</Tabs>

***

## Async Inference

Submit inference requests asynchronously and poll for results later using the `x-bf-async` header. This is useful for long-running requests where you don't want to hold a connection open. See [Async Inference](../../features/async-inference) for full details.

<Note>
  Async inference requires a [Logs Store](../../features/observability/default) to be configured and is not compatible with streaming.
</Note>
