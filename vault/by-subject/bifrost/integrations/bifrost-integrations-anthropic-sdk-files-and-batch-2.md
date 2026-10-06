---
title: "Files and Batch API: Upload a File"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/anthropic-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API: Upload a File."
relates_to: ["bifrost-integrations-anthropic-sdk-files-and-batch", "bifrost-integrations-anthropic-sdk-files-and-batch-3"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/anthropic-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API: Upload a File.

## Upload a File

<Tabs group="provider">
  <Tab title="Anthropic Provider">
    Upload a text file for use with Anthropic:

    ```python theme={null}
    import anthropic

    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )

    # Upload a text file
    text_content = b"This is a test file for Files API integration."

    response = client.beta.files.upload(
        file=("test_upload.txt", text_content, "text/plain"),
    )

    print(f"File ID: {response.id}")
    print(f"Filename: {response.filename}")
    ```
  </Tab>

  <Tab title="OpenAI Provider">
    Upload a JSONL file for OpenAI batch processing:

    ```python theme={null}
    import anthropic

    # Client configured for OpenAI provider
    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        default_headers={"x-model-provider": "openai"}
    )

    # Create JSONL content in OpenAI batch format
    jsonl_content = b'''{"custom_id": "request-1", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "gpt-4o-mini", "messages": [{"role": "user", "content": "Hello!"}], "max_tokens": 100}}
    {"custom_id": "request-2", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "gpt-4o-mini", "messages": [{"role": "user", "content": "How are you?"}], "max_tokens": 100}}'''

    response = client.beta.files.upload(
        file=("batch_input.jsonl", jsonl_content, "application/jsonl"),
    )

    print(f"File ID: {response.id}")
    ```
  </Tab>
</Tabs>

## List Files

<Tabs group="provider">
  <Tab title="Anthropic Provider">
    ```python theme={null}
    import anthropic

    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )

    # List all files
    response = client.beta.files.list()

    for file in response.data:
        print(f"File ID: {file.id}")
        print(f"Filename: {file.filename}")
        print(f"Size: {file.size} bytes")
        print("---")
    ```
  </Tab>

  <Tab title="OpenAI Provider">
    ```python theme={null}
    import anthropic

    # Client configured for OpenAI provider
    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        default_headers={"x-model-provider": "openai"}
    )

    # List all files from OpenAI
    response = client.beta.files.list()

    for file in response.data:
        print(f"File ID: {file.id}, Name: {file.filename}")
    ```
  </Tab>
</Tabs>

## Delete a File

```python theme={null}
import anthropic

client = anthropic.Anthropic(
    base_url="http://localhost:8080/anthropic",
    api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
    default_headers={"x-model-provider": "openai"}  # or omit for anthropic
)

# Delete a file
file_id = "file-abc123"
response = client.beta.files.delete(file_id)

print(f"Deleted file: {file_id}")
```

## Download File Content

Note: Anthropic only allows downloading files created by certain tools (like code execution). OpenAI allows downloading batch output files.

```python theme={null}
import anthropic

client = anthropic.Anthropic(
    base_url="http://localhost:8080/anthropic",
    api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
    default_headers={"x-model-provider": "openai"}
)

# Download file content
file_id = "file-abc123"
response = client.beta.files.download(file_id)

content = response.text()
print(f"File content:\n{content}")
```

***

## Batch API

The Anthropic Batch API is accessed through `beta.messages.batches`. Anthropic's batch API uses **inline requests** rather than file uploads.
