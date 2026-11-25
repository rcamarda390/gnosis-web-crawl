---
title: "Files and Batch API: Upload a File (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: Upload a File (cont. 2)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch-3.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: Upload a File (cont. 2).

## Upload a File (cont. 2)

> [tab] Gemini Provider
>
> ```python theme={null}
> from openai import OpenAI
>
> client = OpenAI(
>     base_url="http://localhost:8080/openai",
>     api_key="your-api-key"
> )
>
> # Create JSONL content using OpenAI-style format (Bifrost converts to Gemini format internally)
> jsonl_content = '''{"custom_id": "request-1", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "gemini-1.5-flash", "messages": [{"role": "user", "content": "Hello!"}], "max_tokens": 100}}
> {"custom_id": "request-2", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "gemini-1.5-flash", "messages": [{"role": "user", "content": "How are you?"}], "max_tokens": 100}}'''
>
> # Upload file (uses Gemini's native file storage)
> response = client.files.create(
>     file=("batch_input.jsonl", jsonl_content.encode(), "application/jsonl"),
>     purpose="batch",
>     extra_body={"provider": "gemini"},
> )
>
> print(f"Uploaded file ID: {response.id}")
> ```

## List Files

```python theme={null}
# List files for OpenAI or Gemini (no S3 config needed)
response = client.files.list(
    extra_query={"provider": "openai"}  # or "gemini"
)

for file in response.data:
    print(f"File ID: {file.id}, Name: {file.filename}")

# For Bedrock (requires S3 config)
response = client.files.list(
    extra_query={
        "provider": "bedrock",
        "storage_config": {
            "s3": {
                "bucket": "your-s3-bucket",
                "region": "us-west-2",
                "prefix": "bifrost-batch-output",
            },
        },
    }
)
```

## Retrieve File Metadata

```python theme={null}
# Retrieve file metadata (specify provider)
file_id = "file-abc123"
response = client.files.retrieve(
    file_id,
    extra_query={"provider": "bedrock"}  # or "openai", "gemini"
)

print(f"File ID: {response.id}")
print(f"Filename: {response.filename}")
print(f"Purpose: {response.purpose}")
print(f"Bytes: {response.bytes}")
```

## Delete a File

```python theme={null}
# Delete file (specify provider)
file_id = "file-abc123"
response = client.files.delete(
    file_id,
    extra_query={"provider": "bedrock"}  # or "openai", "gemini"
)

print(f"Deleted: {response.deleted}")
```

## Download File Content

```python theme={null}
# Download file content (specify provider)
file_id = "file-abc123"
response = client.files.content(
    file_id,
    extra_query={"provider": "bedrock"}  # or "openai", "gemini"
)

# Handle different response types
if hasattr(response, "read"):
    content = response.read()
elif hasattr(response, "content"):
    content = response.content
else:
    content = response

# Decode bytes to string if needed
if isinstance(content, bytes):
    content = content.decode("utf-8")

print(f"File content:\n{content}")
```
