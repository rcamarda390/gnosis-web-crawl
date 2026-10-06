---
title: "Files and Batch API"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API."
relates_to: ["bifrost-integrations-openai-sdk-files-and-batch-2"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API.

> Upload files and create batch jobs for asynchronous processing using the OpenAI SDK through Bifrost across multiple providers.

## Overview

Bifrost supports the OpenAI Files API and Batch API with **cross-provider routing**. This means you can use the familiar OpenAI SDK to manage files and batch jobs across multiple providers including OpenAI, Anthropic, Bedrock, and Gemini.

The provider is specified using `extra_body` (for POST requests) or `extra_query` (for GET requests) parameters.

***

## Client Setup

The base client setup is the same for all providers. The provider is specified per-request:

```python theme={null}
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:8080/openai",
    api_key="your-api-key"  # Your actual API key
)
```

***

## Upload a File

<Note>
  **Bedrock** requires S3 storage configuration. OpenAI and Gemini use their native file storage. Anthropic uses inline requests (no file upload).
</Note>

<Tabs group="provider">
  <Tab title="OpenAI Provider">
    ```python theme={null}
    from openai import OpenAI

    client = OpenAI(
        base_url="http://localhost:8080/openai",
        api_key="your-openai-api-key"
    )

    # Create JSONL content for OpenAI batch format
    jsonl_content = '''{"custom_id": "request-1", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "gpt-4o-mini", "messages": [{"role": "user", "content": "Hello!"}], "max_tokens": 100}}
    {"custom_id": "request-2", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "gpt-4o-mini", "messages": [{"role": "user", "content": "How are you?"}], "max_tokens": 100}}'''

    # Upload file (uses OpenAI's native file storage)
    response = client.files.create(
        file=("batch_input.jsonl", jsonl_content.encode(), "application/jsonl"),
        purpose="batch",
        extra_body={"provider": "openai"},
    )

    print(f"Uploaded file ID: {response.id}")
    ```
  </Tab>

  <Tab title="Bedrock Provider">
    For Bedrock, you need to provide S3 storage configuration:

## Upload a File (cont. 1)

    ```python theme={null}
    from openai import OpenAI

    client = OpenAI(
        base_url="http://localhost:8080/openai",
        api_key="your-api-key"
    )

    # Create JSONL content using OpenAI-style format (Bifrost converts to Bedrock format internally)
    jsonl_content = '''{"custom_id": "request-1", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "anthropic.claude-3-sonnet-20240229-v1:0", "messages": [{"role": "user", "content": "Hello!"}], "max_tokens": 100}}
    {"custom_id": "request-2", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "anthropic.claude-3-sonnet-20240229-v1:0", "messages": [{"role": "user", "content": "How are you?"}], "max_tokens": 100}}'''

    # Upload file with S3 storage configuration
    response = client.files.create(
        file=("batch_input.jsonl", jsonl_content.encode(), "application/jsonl"),
        purpose="batch",
        extra_body={
            "provider": "bedrock",
            "storage_config": {
                "s3": {
                    "bucket": "your-s3-bucket",
                    "region": "us-west-2",
                    "prefix": "bifrost-batch-output",
                },
            },
        },
    )

    print(f"Uploaded file ID: {response.id}")
    ```
  </Tab>

  <Tab title="Anthropic Provider">
    Anthropic uses inline requests for batching (no file upload needed). See the Batch API section below.
  </Tab>
