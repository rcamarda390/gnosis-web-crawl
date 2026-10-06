---
title: "Files and Batch API: Create a Batch"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API: Create a Batch."
relates_to: ["bifrost-integrations-openai-sdk-files-and-batch", "bifrost-integrations-openai-sdk-files-and-batch-2", "bifrost-integrations-openai-sdk-files-and-batch-4"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API: Create a Batch.

## Create a Batch

<Tabs group="provider">
  <Tab title="OpenAI Provider">
    For native OpenAI batching:

    ```python theme={null}
    from openai import OpenAI

    client = OpenAI(
        base_url="http://localhost:8080/openai",
        api_key="your-openai-api-key"
    )

    # First upload a file (see Files API section)
    # Then create batch using the file ID

    batch = client.batches.create(
        input_file_id="file-abc123",
        endpoint="/v1/chat/completions",
        completion_window="24h",
        extra_body={"provider": "openai"},
    )

    print(f"Batch ID: {batch.id}")
    print(f"Status: {batch.status}")
    ```
  </Tab>

  <Tab title="Bedrock Provider">
    For Bedrock, you need to provide output S3 URI:

    ```python theme={null}
    from openai import OpenAI

    client = OpenAI(
        base_url="http://localhost:8080/openai",
        api_key="your-api-key"
    )

    # First upload a file with S3 config (see Files API section)
    # Then create batch using the file ID

    batch = client.batches.create(
        input_file_id="file-abc123",
        endpoint="/v1/chat/completions",
        completion_window="24h",
        extra_body={
            "provider": "bedrock",
            "model": "anthropic.claude-3-sonnet-20240229-v1:0",
            "output_s3_uri": "s3://your-bucket/batch-output",
        },
    )

    print(f"Batch ID: {batch.id}")
    print(f"Status: {batch.status}")
    ```
  </Tab>

  <Tab title="Anthropic Provider">
    Anthropic supports inline requests (no file upload required):

## Create a Batch (cont. 1)

    ```python theme={null}
    from openai import OpenAI

    client = OpenAI(
        base_url="http://localhost:8080/openai",
        api_key="your-anthropic-api-key"
    )

    # Create inline requests for Anthropic
    requests = [
        {
            "custom_id": "request-1",
            "params": {
                "model": "claude-3-sonnet-20240229",
                "max_tokens": 100,
                "messages": [{"role": "user", "content": "Hello!"}]
            }
        },
        {
            "custom_id": "request-2",
            "params": {
                "model": "claude-3-sonnet-20240229",
                "max_tokens": 100,
                "messages": [{"role": "user", "content": "How are you?"}]
            }
        }
    ]

    # Create batch with inline requests (no file ID needed)
    batch = client.batches.create(
        input_file_id="",  # Empty for inline requests
        endpoint="/v1/chat/completions",
        completion_window="24h",
        extra_body={
            "provider": "anthropic",
            "requests": requests,
        },
    )

    print(f"Batch ID: {batch.id}")
    print(f"Status: {batch.status}")
    ```
  </Tab>

  <Tab title="Gemini Provider">
    ```python theme={null}
    from openai import OpenAI

    client = OpenAI(
        base_url="http://localhost:8080/openai",
        api_key="your-api-key"
    )

    # First upload a file with Gemini format (see Files API section)
    # Then create batch using the file ID

    batch = client.batches.create(
        input_file_id="file-abc123",
        endpoint="/v1/chat/completions",
        completion_window="24h",
        extra_body={
            "provider": "gemini",
            "model": "gemini-1.5-flash",
        },
    )

    print(f"Batch ID: {batch.id}")
    print(f"Status: {batch.status}")
    ```
  </Tab>
</Tabs>

## List Batches

```python theme={null}
# List batches (specify provider)
response = client.batches.list(
    limit=10,
    extra_query={
        "provider": "bedrock",  # or "openai", "anthropic", "gemini"
        "model": "anthropic.claude-3-sonnet-20240229-v1:0",  # Required for bedrock
    }
)

for batch in response.data:
    print(f"Batch ID: {batch.id}, Status: {batch.status}")
```
