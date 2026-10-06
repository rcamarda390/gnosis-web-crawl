---
title: "Overview: Responses API (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/openai-sdk/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Responses API (cont. 1)."
relates_to: ["bifrost-integrations-openai-sdk-overview", "bifrost-integrations-openai-sdk-overview-3"]
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/openai-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Responses API (cont. 1).

## Responses API (cont. 1)

  <Tab title="JavaScript">
    ```javascript theme={null}
    import OpenAI from "openai";

    const openai = new OpenAI({
      baseURL: "http://localhost:8080/openai",
      apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
    });

    // Submit async request
    const initial = await openai.responses.create(
      { model: "openai/gpt-4o-mini", input: "Tell me a short story." },
      { headers: { "x-bf-async": "true" } }
    );

    // If status is "completed", the request completed synchronously
    if (initial.status === "completed") {
      console.log(initial.output_text);
    } else {
      // Poll until completed
      while (true) {
        await new Promise((r) => setTimeout(r, 2000));
        const poll = await openai.responses.create(
          { model: "openai/gpt-4o-mini", input: "Tell me a short story." },
          { headers: { "x-bf-async-id": initial.id } }
        );
        if (poll.status === "completed") {
          console.log(poll.output_text);
          break;
        }
      }
    }
    ```
  </Tab>
</Tabs>

## Async Headers

| Header | Description |
| - | - |
| `x-bf-async: true` | Submit the request as an async job. Returns immediately with a job ID. |
| `x-bf-async-id: <job-id>` | Poll for results of a previously submitted async job. |
| `x-bf-async-job-result-ttl: <seconds>` | Override the default result TTL (default: 3600s). |

***

## Supported Features

The OpenAI integration supports all features that are available in both the OpenAI SDK and Bifrost core functionality. If the OpenAI SDK supports a feature and Bifrost supports it, the integration will work seamlessly.

***

## Next Steps

* **[Files and Batch API](./files-and-batch)** - File uploads and batch processing
* **[Anthropic SDK](../anthropic-sdk/overview)** - Claude integration patterns
* **[Google GenAI SDK](../genai-sdk)** - Gemini integration patterns
* **[Configuration](../../quickstart/README)** - Bifrost setup and configuration
* **[Core Features](../../features/)** - Advanced Bifrost capabilities

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
