---
title: "Files and Batch API: List Files"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: List Files."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch-4.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: List Files.

## List Files

> [tab] Gemini Provider
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions
>
> client = genai.Client(
>     api_key="<YOUR-GEMINI-API-KEY>",  # Replace with your Gemini API key.
>     http_options=HttpOptions(
>         base_url="http://localhost:8080/genai",
>         headers={"x-model-provider": "gemini"}
>     )
> )
>
> # List files
> for file in client.files.list(config={'page_size': 50}):
>     print(f"File name: {file.name}")
>     print(f"Display name: {file.display_name}")
>     if hasattr(file, 'size_bytes'):
>         print(f"Size: {file.size_bytes} bytes")
>     print("---")
> ```

> [tab] OpenAI Provider
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions
>
> client = genai.Client(
>     api_key="<YOUR-OPENAI-API-KEY>",  # Replace with your OpenAI API key.
>     http_options=HttpOptions(
>         base_url="http://localhost:8080/genai",
>         headers={"x-model-provider": "openai"}
>     )
> )
>
> # List files from OpenAI
> for file in client.files.list(config={'page_size': 50}):
>     print(f"File name: {file.name}")
>     print(f"Display name: {file.display_name}")
>     print("---")
> ```

> [tab] Anthropic Provider
>
> > [!WARNING]
> >
> > File listing is not supported for Anthropic via this API.

> [tab] Bedrock Provider
>
> > [!WARNING]
> >
> > Use the [Bedrock SDK](by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch.md) for file listing with S3 storage.

## Retrieve File Metadata

```python theme={null}
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(
    api_key="your-api-key",
    http_options=HttpOptions(
        base_url="http://localhost:8080/genai",
        headers={"x-model-provider": "gemini"}  # or "openai"
    )
)

# Retrieve file metadata by name
file_name = "files/abc123"
response = client.files.get(name=file_name)

print(f"File name: {response.name}")
print(f"Display name: {response.display_name}")
if hasattr(response, 'size_bytes'):
    print(f"Size: {response.size_bytes} bytes")
```

## Delete a File

```python theme={null}
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(
    api_key="your-api-key",
    http_options=HttpOptions(
        base_url="http://localhost:8080/genai",
        headers={"x-model-provider": "gemini"}  # or "openai"
    )
)

# Delete a file
file_name = "files/abc123"
client.files.delete(name=file_name)

print(f"Deleted file: {file_name}")
```

## Batch API

Batches are managed through the client.batches namespace. The GenAI SDK supports both file-based and inline batch creation.

## Create a Batch with File

> [tab] Gemini Provider
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions, UploadFileConfig
> import json
> import tempfile
>
> client = genai.Client(
>     api_key="<YOUR-GEMINI-API-KEY>",  # Replace with your Gemini API key.
>     http_options=HttpOptions(
>         base_url="http://localhost:8080/genai",
>         headers={"x-model-provider": "gemini"}
>     )
> )
>
> # Create batch input JSON content (Gemini format)
> batch_request = json.dumps({
>     "key": "request_1",
>     "request": {
>         "contents": [
>             {"parts": [{"text": "Hello! Say hi back briefly."}], "role": "user"}
>         ]
>     }
> })
>
> # Write to temporary file and upload
> with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
>     f.write(batch_request)
>     temp_file_path = f.name
>
> uploaded_file = client.files.upload(
>     file=temp_file_path,
>     config=UploadFileConfig(display_name='batch_input_gemini')
> )
>
> # Create batch job using file reference
> batch_job = client.batches.create(
>     model="gemini-1.5-flash",
>     src=uploaded_file.name,
> )
>
> print(f"Batch name: {batch_job.name}")
> print(f"State: {batch_job.state}")
> ```
