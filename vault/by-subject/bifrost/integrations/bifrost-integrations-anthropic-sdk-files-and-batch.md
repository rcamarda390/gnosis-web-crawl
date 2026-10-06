---
title: "Files and Batch API"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/anthropic-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API."
relates_to: ["bifrost-integrations-anthropic-sdk-files-and-batch-2"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/anthropic-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API.

> Upload files and create batch jobs for asynchronous processing using the Anthropic SDK through Bifrost across multiple providers.

## Overview

Bifrost supports the Anthropic Files API and Batch API (via the `beta` namespace) with **cross-provider routing**. This means you can use the Anthropic SDK to manage files and batch jobs across multiple providers including Anthropic, OpenAI, and Gemini.

The provider is specified using the `x-model-provider` header in `default_headers`.

<Note>
  **Bedrock Limitation:** Bedrock batch operations require file-based input with S3 storage, which is not supported via the Anthropic SDK's inline batch API. For Bedrock batch operations, use the [Bedrock SDK](../bedrock-sdk/files-and-batch) directly.
</Note>

***

## Client Setup

<Note>
  Replace `<YOUR-BIFROST-VIRTUAL-KEY>` with your actual Bifrost virtual key. The Anthropic SDK sends this value in `x-api-key`, which Bifrost parses as a virtual key.
</Note>

### Anthropic Provider (Default)

```python theme={null}
import anthropic

client = anthropic.Anthropic(
    base_url="http://localhost:8080/anthropic",
    api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
)
```

### Cross-Provider Client

To route requests to a different provider, set the `x-model-provider` header:

<Tabs group="provider">
  <Tab title="OpenAI Provider">
    ```python theme={null}
    import anthropic

    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        default_headers={"x-model-provider": "openai"}
    )
    ```
  </Tab>

  <Tab title="Bedrock Provider">
    ```python theme={null}
    import anthropic

    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        default_headers={"x-model-provider": "bedrock"}
    )
    ```

    <Warning>
      Bedrock can be used for chat completions via the Anthropic SDK, but **batch operations are not supported**. Bedrock requires file-based batch input with S3 storage. Use the [Bedrock SDK](../bedrock-sdk/files-and-batch) for batch operations.
    </Warning>
  </Tab>

  <Tab title="Gemini Provider">
    ```python theme={null}
    import anthropic

    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        default_headers={"x-model-provider": "gemini"}
    )
    ```
  </Tab>
</Tabs>

***

## Files API

The Files API is accessed through the `beta.files` namespace. Note that file support varies by provider.
