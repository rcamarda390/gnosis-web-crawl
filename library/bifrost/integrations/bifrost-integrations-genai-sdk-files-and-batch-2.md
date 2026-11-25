---
title: "Files and Batch API: Upload a File"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: Upload a File."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch-3.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: Upload a File.

## Upload a File

> [tab] Gemini Provider
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions, UploadFileConfig
> import json
> import tempfile
>
> def add_gemini_header():
>     return {"x-model-provider": "gemini"}
>
> client = genai.Client(
>     api_key="<YOUR-GEMINI-API-KEY>",  # Replace with your gemini api key.
>     http_options=HttpOptions(
>         base_url="http://localhost:8080/genai",
>         headers=add_gemini_header()
>     )
> )
>
> # Create JSON content for Gemini batch format
> def create_gemini_batch_json(num_requests: int = 2) -> str:
>     requests_list = []
>     for i in range(num_requests):
>         request = {
>             "key": f"request_{i+1}",
>             "request": {
>                 "contents": [
>                     {
>                         "parts": [{"text": f"Hello, this is test message {i+1}. Say hi back briefly."}],
>                         "role": "user"
>                     }
>                 ]
>             }
>         }
>         requests_list.append(json.dumps(request))
>     return "\n".join(requests_list)
>
> # Write content to a temporary file
> json_content = create_gemini_batch_json(num_requests=2)
> with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
>     f.write(json_content)
>     temp_file_path = f.name
>
> # Upload the file
> response = client.files.upload(
>     file=temp_file_path,
>     config=UploadFileConfig(display_name='batch_input_gemini')
> )
>
> print(f"File name: {response.name}")
> print(f"Display name: {response.display_name}")
> ```

## Upload a File (cont. 1)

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
> # Create JSONL content for OpenAI batch format
> def create_openai_batch_jsonl(model_id: str, num_requests: int = 2) -> str:
>     lines = []
>     for i in range(num_requests):
>         record = {
>             "custom_id": f"request-{i+1}",
>             "method": "POST",
>             "url": "/v1/chat/completions",
>             "body": {
>                 "model": model_id,
>                 "messages": [
>                     {"role": "user", "content": f"Hello, this is test message {i+1}. Say hi back briefly."}
>                 ],
>                 "max_tokens": 100,
>             },
>         }
>         lines.append(json.dumps(record))
>     return "\n".join(lines)
>
> # Write content to a temporary file
> jsonl_content = create_openai_batch_jsonl("gpt-4o-mini")
> with tempfile.NamedTemporaryFile(mode='w', suffix='.jsonl', delete=False) as f:
>     f.write(jsonl_content)
>     temp_file_path = f.name
>
> # Upload the file
> response = client.files.upload(
>     file=temp_file_path,
>     config=UploadFileConfig(display_name='batch_input_openai')
> )
>
> print(f"File name: {response.name}")
> ```

> [tab] Anthropic Provider
>
> > [!WARNING]
> >
> > Anthropic does not support file uploads for batch processing via this API. Use inline batch requests instead (see Batch API section).

> [tab] Bedrock Provider
>
> > [!WARNING]
> >
> > Bedrock requires S3-based file storage. Use the [Bedrock SDK](by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch.md) for file operations.
