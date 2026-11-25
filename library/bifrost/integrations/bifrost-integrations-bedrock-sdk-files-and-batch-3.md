---
title: "Files and Batch API: Upload a File (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: Upload a File (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch-4.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: Upload a File (cont. 1).

## Upload a File (cont. 1)

> [tab] OpenAI Provider
>
> > [!NOTE]
> >
> > No S3 configuration required. Files are stored in OpenAI's native storage. The bucket/key values are identifiers used by Bifrost for routing.
>
> ```python theme={null}
> import boto3
> import json
> import time
>
> def add_openai_header(request, **kwargs):
>     request.headers["x-model-provider"] = "openai"
>
> s3_client = boto3.client(
>     "s3",
>     region_name="us-west-2",
>     endpoint_url="http://localhost:8080/bedrock/files",
> )
> s3_client.meta.events.register("before-send", add_openai_header)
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
> # Create content
> jsonl_content = create_openai_batch_jsonl("gpt-4o-mini")
>
> # Upload file (bucket/key are routing identifiers, not actual S3 paths)
> response = s3_client.put_object(
>     Bucket="openai-files",
>     Key=f"batch_input_{int(time.time())}.jsonl",
>     Body=jsonl_content.encode(),
>     ContentType="application/jsonl",
> )
>
> # Extract file ID from ETag header
> file_id = response.get("ETag", "").strip('"')
> print(f"Uploaded file ID: {file_id}")
> ```

## Upload a File (cont. 2)

> [tab] Gemini Provider
>
> > [!NOTE]
> >
> > No S3 configuration required. Files are stored in Google Cloud Storage. The bucket/key values are identifiers used by Bifrost for routing.
>
> ```python theme={null}
> import boto3
> import json
> import time
>
> def add_gemini_header(request, **kwargs):
>     request.headers["x-model-provider"] = "gemini"
>
> s3_client = boto3.client(
>     "s3",
>     region_name="us-west-2",
>     endpoint_url="http://localhost:8080/bedrock/files",
> )
> s3_client.meta.events.register("before-send", add_gemini_header)
>
> # Create JSONL content for Gemini batch format
> def create_gemini_batch_jsonl(model_id: str, num_requests: int = 2) -> str:
>     lines = []
>     for i in range(num_requests):
>         record = {
>             "request": {
>                 "contents": [
>                     {
>                         "role": "user",
>                         "parts": [
>                             {"text": f"Hello, this is test message {i+1}. Say hi back briefly."}
>                         ],
>                     }
>                 ],
>                 "generationConfig": {"maxOutputTokens": 100},
>             },
>             "metadata": {"key": f"request-{i+1}"},
>         }
>         lines.append(json.dumps(record))
>     return "\n".join(lines)
>
> # Create content
> jsonl_content = create_gemini_batch_jsonl("gemini-1.5-flash")
>
> # Upload file (bucket/key are routing identifiers, not actual S3 paths)
> response = s3_client.put_object(
>     Bucket="gemini-files",
>     Key=f"batch_input_{int(time.time())}.jsonl",
>     Body=jsonl_content.encode(),
>     ContentType="application/jsonl",
> )
>
> file_id = response.get("ETag", "").strip('"')
> print(f"Uploaded file ID: {file_id}")
> ```
