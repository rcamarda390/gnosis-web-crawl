---
title: "Files and Batch API: Create a Batch"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: Create a Batch."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch-4.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: Create a Batch.

## Create a Batch

> [!NOTE]
>
> With a virtual key that restricts models on the provider, file-based batches (input_file_id or input_blob) need a key that allows every model of the provider on OpenAI and Azure, and a supplied, allowed model on Gemini, Vertex, and Bedrock; a custom provider follows its base provider. See [Batches defined by an uploaded file](https://docs.getbifrost.ai/features/governance/virtual-keys.md#batches-defined-by-an-uploaded-file). Inline batches are checked per item, and a request naming a file or blob together with inline requests is refused with 400.

> [tab] OpenAI Provider
>
> For native OpenAI batching:
>
> ```python theme={null}
> from openai import OpenAI
>
> client = OpenAI(
>     base_url="http://localhost:8080/openai",
>     api_key="your-openai-api-key"
> )
>
> # First upload a file (see Files API section)
> # Then create batch using the file ID
>
> batch = client.batches.create(
>     input_file_id="file-abc123",
>     endpoint="/v1/chat/completions",
>     completion_window="24h",
>     extra_body={"provider": "openai"},
> )
>
> print(f"Batch ID: {batch.id}")
> print(f"Status: {batch.status}")
> ```

> [tab] Bedrock Provider
>
> For Bedrock, you need to provide output S3 URI:
>
> ```python theme={null}
> from openai import OpenAI
>
> client = OpenAI(
>     base_url="http://localhost:8080/openai",
>     api_key="your-api-key"
> )
>
> # First upload a file with S3 config (see Files API section)
> # Then create batch using the file ID
>
> batch = client.batches.create(
>     input_file_id="file-abc123",
>     endpoint="/v1/chat/completions",
>     completion_window="24h",
>     extra_body={
>         "provider": "bedrock",
>         "model": "anthropic.claude-3-sonnet-20240229-v1:0",
>         "output_s3_uri": "s3://your-bucket/batch-output",
>     },
> )
>
> print(f"Batch ID: {batch.id}")
> print(f"Status: {batch.status}")
> ```

## Create a Batch (cont. 1)

> [tab] Anthropic Provider
>
> Anthropic supports inline requests (no file upload required):
>
> ```python theme={null}
> from openai import OpenAI
>
> client = OpenAI(
>     base_url="http://localhost:8080/openai",
>     api_key="your-anthropic-api-key"
> )
>
> # Create inline requests for Anthropic
> requests = [
>     {
>         "custom_id": "request-1",
>         "params": {
>             "model": "claude-3-sonnet-20240229",
>             "max_tokens": 100,
>             "messages": [{"role": "user", "content": "Hello!"}]
>         }
>     },
>     {
>         "custom_id": "request-2",
>         "params": {
>             "model": "claude-3-sonnet-20240229",
>             "max_tokens": 100,
>             "messages": [{"role": "user", "content": "How are you?"}]
>         }
>     }
> ]
>
> # Create batch with inline requests (no file ID needed)
> batch = client.batches.create(
>     input_file_id="",  # Empty for inline requests
>     endpoint="/v1/chat/completions",
>     completion_window="24h",
>     extra_body={
>         "provider": "anthropic",
>         "requests": requests,
>     },
> )
>
> print(f"Batch ID: {batch.id}")
> print(f"Status: {batch.status}")
> ```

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
> # First upload a file with Gemini format (see Files API section)
> # Then create batch using the file ID
>
> batch = client.batches.create(
>     input_file_id="file-abc123",
>     endpoint="/v1/chat/completions",
>     completion_window="24h",
>     extra_body={
>         "provider": "gemini",
>         "model": "gemini-1.5-flash",
>     },
> )
>
> print(f"Batch ID: {batch.id}")
> print(f"Status: {batch.status}")
> ```
