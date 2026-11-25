---
title: "Files and Batch API: Create a Batch with File (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: Create a Batch with File (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch-3.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch-5.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: Create a Batch with File (cont. 1).

## Create a Batch with File (cont. 1)

> [tab] OpenAI Provider
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions, UploadFileConfig
> import json
> import tempfile
>
> client = genai.Client(
>     api_key="<YOUR-OPENAI-API-KEY>",  # Replace with your OpenAI API key.
>     http_options=HttpOptions(
>         base_url="http://localhost:8080/genai",
>         headers={"x-model-provider": "openai"}
>     )
> )
>
> # Create batch input JSONL content (OpenAI format)
> batch_request = json.dumps({
>     "custom_id": "request-1",
>     "method": "POST",
>     "url": "/v1/chat/completions",
>     "body": {
>         "model": "gpt-4o-mini",
>         "messages": [{"role": "user", "content": "Hello! Say hi back briefly."}],
>         "max_tokens": 100
>     }
> })
>
> # Write to temporary file and upload
> with tempfile.NamedTemporaryFile(mode='w', suffix='.jsonl', delete=False) as f:
>     f.write(batch_request)
>     temp_file_path = f.name
>
> uploaded_file = client.files.upload(
>     file=temp_file_path,
>     config=UploadFileConfig(display_name='batch_input_openai')
> )
>
> # Create batch job using file reference
> batch_job = client.batches.create(
>     model="gpt-4o-mini",
>     src=uploaded_file.name,
> )
>
> print(f"Batch name: {batch_job.name}")
> print(f"State: {batch_job.state}")
> ```

> [tab] Anthropic Provider
>
> > [!WARNING]
> >
> > Anthropic does not support file-based batch creation. Use inline requests instead.

> [tab] Bedrock Provider
>
> > [!WARNING]
> >
> > Use the [Bedrock SDK](by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch.md) for Bedrock batch operations with S3 storage.

## Create a Batch with Inline Requests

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
> # Create inline requests
> inline_requests = [
>     {
>         "contents": [
>             {
>                 "parts": [{"text": "What is 2+2?"}],
>                 "role": "user"
>             }
>         ],
>         "config": {"response_modalities": ["TEXT"]}
>     },
>     {
>         "contents": [
>             {
>                 "parts": [{"text": "What is the capital of France?"}],
>                 "role": "user"
>             }
>         ],
>         "config": {"response_modalities": ["TEXT"]}
>     }
> ]
>
> # Create batch job with inline requests
> batch_job = client.batches.create(
>     model="gemini-1.5-flash",
>     src=inline_requests,
> )
>
> print(f"Batch name: {batch_job.name}")
> print(f"State: {batch_job.state}")
> ```

## Create a Batch with Inline Requests (cont. 1)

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
> # Create inline requests (OpenAI format via Bifrost translation)
> inline_requests = [
>     {
>         "contents": [
>             {
>                 "parts": [{"text": "What is 2+2?"}],
>                 "role": "user"
>             }
>         ],
>         "config": {"response_modalities": ["TEXT"]}
>     },
>     {
>         "contents": [
>             {
>                 "parts": [{"text": "What is the capital of France?"}],
>                 "role": "user"
>             }
>         ],
>         "config": {"response_modalities": ["TEXT"]}
>     }
> ]
>
> batch_job = client.batches.create(
>     model="gpt-4o-mini",
>     src=inline_requests,
> )
>
> print(f"Batch name: {batch_job.name}")
> print(f"State: {batch_job.state}")
> ```
