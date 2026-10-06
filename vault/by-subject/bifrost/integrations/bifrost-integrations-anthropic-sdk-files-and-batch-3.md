---
title: "Files and Batch API: Create a Batch with Inline Requests"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/anthropic-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API: Create a Batch with Inline Requests."
relates_to: ["bifrost-integrations-anthropic-sdk-files-and-batch", "bifrost-integrations-anthropic-sdk-files-and-batch-2", "bifrost-integrations-anthropic-sdk-files-and-batch-4"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/anthropic-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API: Create a Batch with Inline Requests.

## Create a Batch with Inline Requests

<Tabs group="provider">
  <Tab title="Anthropic Provider">
    ```python theme={null}
    import anthropic

    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )

    # Create batch with inline requests
    batch_requests = [
        {
            "custom_id": "request-1",
            "params": {
                "model": "claude-3-sonnet-20240229",
                "max_tokens": 100,
                "messages": [
                    {"role": "user", "content": "What is 2+2?"}
                ]
            }
        },
        {
            "custom_id": "request-2",
            "params": {
                "model": "claude-3-sonnet-20240229",
                "max_tokens": 100,
                "messages": [
                    {"role": "user", "content": "What is the capital of France?"}
                ]
            }
        }
    ]

    batch = client.beta.messages.batches.create(requests=batch_requests)

    print(f"Batch ID: {batch.id}")
    print(f"Status: {batch.processing_status}")
    ```
  </Tab>

  <Tab title="OpenAI Provider">
    When routing to OpenAI, use OpenAI-compatible models:

## Create a Batch with Inline Requests (cont. 1)

    ```python theme={null}
    import anthropic

    # Client configured for OpenAI provider
    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        default_headers={"x-model-provider": "openai"}
    )

    # Create batch with inline requests (using OpenAI models)
    batch_requests = [
        {
            "custom_id": "request-1",
            "params": {
                "model": "gpt-4o-mini",
                "max_tokens": 100,
                "messages": [
                    {"role": "user", "content": "What is 2+2?"}
                ]
            }
        },
        {
            "custom_id": "request-2",
            "params": {
                "model": "gpt-4o-mini",
                "max_tokens": 100,
                "messages": [
                    {"role": "user", "content": "What is the capital of France?"}
                ]
            }
        }
    ]

    batch = client.beta.messages.batches.create(requests=batch_requests)

    print(f"Batch ID: {batch.id}")
    print(f"Status: {batch.processing_status}")
    ```
  </Tab>

  <Tab title="Gemini Provider">
    When routing to Gemini:

## Create a Batch with Inline Requests (cont. 2)

    ```python theme={null}
    import anthropic

    # Client configured for Gemini provider
    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        default_headers={"x-model-provider": "gemini"}
    )

    # Create batch with inline requests (using Gemini models)
    batch_requests = [
        {
            "custom_id": "request-1",
            "params": {
                "model": "gemini-1.5-flash",
                "max_tokens": 100,
                "messages": [
                    {"role": "user", "content": "What is 2+2?"}
                ]
            }
        },
        {
            "custom_id": "request-2",
            "params": {
                "model": "gemini-1.5-flash",
                "max_tokens": 100,
                "messages": [
                    {"role": "user", "content": "What is the capital of France?"}
                ]
            }
        }
    ]

    batch = client.beta.messages.batches.create(requests=batch_requests)

    print(f"Batch ID: {batch.id}")
    print(f"Status: {batch.processing_status}")
    ```
  </Tab>
</Tabs>

<Note>
  **Bedrock Note:** Bedrock requires file-based batch creation with S3 storage. When routing to Bedrock from the Anthropic SDK, you'll need to use the Bedrock SDK directly for batch operations. See the [Bedrock SDK documentation](../bedrock-sdk/files-and-batch) for details.
</Note>
