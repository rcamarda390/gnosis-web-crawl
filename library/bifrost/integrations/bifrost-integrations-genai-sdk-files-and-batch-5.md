---
title: "Files and Batch API: Create a Batch with Inline Requests (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: Create a Batch with Inline Requests (cont. 2)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch-4.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch-6.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: Create a Batch with Inline Requests (cont. 2).

## Create a Batch with Inline Requests (cont. 2)

> [tab] Anthropic Provider
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions
>
> client = genai.Client(
>     api_key="<YOUR-ANTHROPIC-API-KEY>",  # Replace with your Anthropic API key.
>     http_options=HttpOptions(
>         base_url="http://localhost:8080/genai",
>         headers={"x-model-provider": "anthropic"}
>     )
> )
>
> # Create inline requests for Anthropic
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
>     model="claude-3-sonnet-20240229",
>     src=inline_requests,
> )
>
> print(f"Batch name: {batch_job.name}")
> print(f"State: {batch_job.state}")
> ```

> [tab] Bedrock Provider
>
> > [!WARNING]
> >
> > Use the [Bedrock SDK](by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch.md) for Bedrock batch operations.

## List Batches

```python theme={null}
from google import genai
from google.genai.types import HttpOptions, ListBatchJobsConfig

client = genai.Client(
    api_key="your-api-key",
    http_options=HttpOptions(
        base_url="http://localhost:8080/genai",
        headers={"x-model-provider": "gemini"}  # or "openai", "anthropic"
    )
)

# List batch jobs
for job in client.batches.list(config=ListBatchJobsConfig(page_size=10)):
    print(f"Batch name: {job.name}")
    print(f"State: {job.state}")
    print("---")
```

## Retrieve Batch Status

```python theme={null}
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(
    api_key="your-api-key",
    http_options=HttpOptions(
        base_url="http://localhost:8080/genai",
        headers={"x-model-provider": "gemini"}  # or "openai", "anthropic"
    )
)

# Get batch job status
batch_name = "batches/abc123"
batch_job = client.batches.get(name=batch_name)

print(f"Batch name: {batch_job.name}")
print(f"State: {batch_job.state}")
```

## Cancel a Batch

```python theme={null}
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(
    api_key="your-api-key",
    http_options=HttpOptions(
        base_url="http://localhost:8080/genai",
        headers={"x-model-provider": "gemini"}  # or "openai", "anthropic"
    )
)

# Cancel batch job
batch_name = "batches/abc123"
cancelled_job = client.batches.cancel(name=batch_name)

print(f"Batch name: {cancelled_job.name}")
print(f"State: {cancelled_job.state}")  # JOB_STATE_CANCELLING or JOB_STATE_CANCELLED
```

## Delete a Batch

```python theme={null}
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(
    api_key="your-api-key",
    http_options=HttpOptions(
        base_url="http://localhost:8080/genai",
        headers={"x-model-provider": "gemini"}  # or "openai", "anthropic"
    )
)

# Delete batch job
batch_name = "batches/abc123"
client.batches.delete(name=batch_name)

print(f"Deleted batch: {batch_name}")
```
