---
title: "Overview: Messages"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/anthropic-sdk/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Messages."
relates_to: ["bifrost-integrations-anthropic-sdk-overview", "bifrost-integrations-anthropic-sdk-overview-2"]
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/anthropic-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Messages.

## Messages

<Tabs group="anthropic-sdk">
  <Tab title="Python">
    ```python theme={null}
    import anthropic
    import time

    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )

    # Submit async request
    initial = client.messages.create(
        model="anthropic/claude-sonnet-4-20250514",
        max_tokens=256,
        messages=[{"role": "user", "content": "Tell me a short story."}],
        extra_headers={"x-bf-async": "true"}
    )

    # If content is present, the request completed synchronously
    if initial.content:
        print(initial.content[0].text)
    else:
        # Poll until completed
        while True:
            time.sleep(2)
            poll = client.messages.create(
                model="anthropic/claude-sonnet-4-20250514",
                max_tokens=256,
                messages=[{"role": "user", "content": "Tell me a short story."}],
                extra_headers={"x-bf-async-id": initial.id}
            )
            if poll.content:
                print(poll.content[0].text)
                break
    ```
  </Tab>

## Messages (cont. 1)

  <Tab title="JavaScript">
    ```javascript theme={null}
    import Anthropic from "@anthropic-ai/sdk";

    const anthropic = new Anthropic({
      baseURL: "http://localhost:8080/anthropic",
      apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>", // Replace with your actual Bifrost virtual key.
    });

    // Submit async request
    const initial = await anthropic.messages.create(
      {
        model: "anthropic/claude-sonnet-4-20250514",
        max_tokens: 256,
        messages: [{ role: "user", content: "Tell me a short story." }],
      },
      { headers: { "x-bf-async": "true" } }
    );

    // If content is present, the request completed synchronously
    if (initial.content?.length > 0) {
      console.log(initial.content[0].text);
    } else {
      // Poll until completed
      while (true) {
        await new Promise((r) => setTimeout(r, 2000));
        const poll = await anthropic.messages.create(
          {
            model: "anthropic/claude-sonnet-4-20250514",
            max_tokens: 256,
            messages: [{ role: "user", content: "Tell me a short story." }],
          },
          { headers: { "x-bf-async-id": initial.id } }
        );
        if (poll.content?.length > 0) {
          console.log(poll.content[0].text);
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

The Anthropic integration supports all features that are available in both the Anthropic SDK and Bifrost core functionality. If the Anthropic SDK supports a feature and Bifrost supports it, the integration will work seamlessly.

***

## Next Steps

* **[Files and Batch API](./files-and-batch)** - File uploads and batch processing
* **[OpenAI SDK](../openai-sdk/overview)** - GPT integration patterns
* **[Google GenAI SDK](../genai-sdk)** - Gemini integration patterns
* **[Configuration](../../quickstart/README)** - Bifrost setup and configuration
* **[Core Features](../../features/)** - Advanced Bifrost capabilities

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
