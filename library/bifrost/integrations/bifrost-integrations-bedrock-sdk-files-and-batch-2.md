---
title: "Files and Batch API: Helper Function for Provider-Specific Clients"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: Helper Function for Provider-Specific Clients."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch-3.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: Helper Function for Provider-Specific Clients.

## Helper Function for Provider-Specific Clients

```python theme={null}
import boto3

def create_provider_header_handler(provider: str):
    """Create a header handler function for a specific provider"""
    def add_provider_header(request, **kwargs):
        request.headers["x-model-provider"] = provider
    return add_provider_header

def get_provider_s3_client(provider: str):
    """Create S3 client with x-model-provider header"""
    client = boto3.client(
        "s3",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock/files",
    )
    client.meta.events.register("before-send", create_provider_header_handler(provider))
    return client

def get_provider_bedrock_client(provider: str):
    """Create Bedrock batch client with x-model-provider header"""
    client = boto3.client(
        "bedrock",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock",
    )
    client.meta.events.register("before-send", create_provider_header_handler(provider))
    return client
```

## Files API (S3-Compatible)

Files are managed through Bifrost's S3-compatible endpoint.

## Upload a File

> [tab] Bedrock Provider
>
> ```python theme={null}
> import boto3
> import json
> import time
>
> def add_bedrock_header(request, **kwargs):
>     request.headers["x-model-provider"] = "bedrock"
>
> s3_client = boto3.client(
>     "s3",
>     region_name="us-west-2",
>     endpoint_url="http://localhost:8080/bedrock/files",
> )
> s3_client.meta.events.register("before-send", add_bedrock_header)
>
> # Create JSONL content for Bedrock batch format
> def create_bedrock_batch_jsonl(model_id: str, num_requests: int = 2) -> str:
>     lines = []
>     for i in range(num_requests):
>         record = {
>             "recordId": f"request-{i+1}",
>             "modelInput": {
>                 "messages": [
>                     {
>                         "role": "user",
>                         "content": [
>                             {"text": f"Hello, this is test message {i+1}. Say hi back briefly."}
>                         ],
>                     }
>                 ],
>                 "inferenceConfig": {"maxTokens": 100},
>             },
>         }
>         lines.append(json.dumps(record))
>     return "\n".join(lines)
>
> # Create content
> jsonl_content = create_bedrock_batch_jsonl("anthropic.claude-3-sonnet-20240229-v1:0")
>
> # Upload to S3
> s3_bucket = "your-s3-bucket"
> s3_key = f"bifrost-batch-input/batch_input_{int(time.time())}.jsonl"
>
> response = s3_client.put_object(
>     Bucket=s3_bucket,
>     Key=s3_key,
>     Body=jsonl_content.encode(),
>     ContentType="application/jsonl",
> )
>
> # Extract file ID from ETag header
> file_id = response.get("ETag", "").strip('"')
> print(f"Uploaded file ID: {file_id}")
> print(f"S3 URI: s3://{s3_bucket}/{s3_key}")
> ```
