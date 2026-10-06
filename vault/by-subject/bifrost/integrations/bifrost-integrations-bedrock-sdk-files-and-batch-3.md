---
title: "Files and Batch API: Upload a File"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API: Upload a File."
relates_to: ["bifrost-integrations-bedrock-sdk-files-and-batch", "bifrost-integrations-bedrock-sdk-files-and-batch-2", "bifrost-integrations-bedrock-sdk-files-and-batch-4"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API: Upload a File.

## Upload a File

<Tabs group="provider">
  <Tab title="Bedrock Provider">
    ```python theme={null}
    import boto3
    import json
    import time

    def add_bedrock_header(request, **kwargs):
        request.headers["x-model-provider"] = "bedrock"

    s3_client = boto3.client(
        "s3",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock/files",
    )
    s3_client.meta.events.register("before-send", add_bedrock_header)

    # Create JSONL content for Bedrock batch format
    def create_bedrock_batch_jsonl(model_id: str, num_requests: int = 2) -> str:
        lines = []
        for i in range(num_requests):
            record = {
                "recordId": f"request-{i+1}",
                "modelInput": {
                    "messages": [
                        {
                            "role": "user",
                            "content": [
                                {"text": f"Hello, this is test message {i+1}. Say hi back briefly."}
                            ],
                        }
                    ],
                    "inferenceConfig": {"maxTokens": 100},
                },
            }
            lines.append(json.dumps(record))
        return "\n".join(lines)

    # Create content
    jsonl_content = create_bedrock_batch_jsonl("anthropic.claude-3-sonnet-20240229-v1:0")

    # Upload to S3
    s3_bucket = "your-s3-bucket"
    s3_key = f"bifrost-batch-input/batch_input_{int(time.time())}.jsonl"

    response = s3_client.put_object(
        Bucket=s3_bucket,
        Key=s3_key,
        Body=jsonl_content.encode(),
        ContentType="application/jsonl",
    )

    # Extract file ID from ETag header
    file_id = response.get("ETag", "").strip('"')
    print(f"Uploaded file ID: {file_id}")
    print(f"S3 URI: s3://{s3_bucket}/{s3_key}")
    ```
  </Tab>

## Upload a File (cont. 1)

  <Tab title="OpenAI Provider">
    <Note>
      **No S3 configuration required.** Files are stored in OpenAI's native storage. The bucket/key values are identifiers used by Bifrost for routing.
    </Note>

    ```python theme={null}
    import boto3
    import json
    import time

    def add_openai_header(request, **kwargs):
        request.headers["x-model-provider"] = "openai"

    s3_client = boto3.client(
        "s3",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock/files",
    )
    s3_client.meta.events.register("before-send", add_openai_header)

    # Create JSONL content for OpenAI batch format
    def create_openai_batch_jsonl(model_id: str, num_requests: int = 2) -> str:
        lines = []
        for i in range(num_requests):
            record = {
                "custom_id": f"request-{i+1}",
                "method": "POST",
                "url": "/v1/chat/completions",
                "body": {
                    "model": model_id,
                    "messages": [
                        {"role": "user", "content": f"Hello, this is test message {i+1}. Say hi back briefly."}
                    ],
                    "max_tokens": 100,
                },
            }
            lines.append(json.dumps(record))
        return "\n".join(lines)

    # Create content
    jsonl_content = create_openai_batch_jsonl("gpt-4o-mini")

    # Upload file (bucket/key are routing identifiers, not actual S3 paths)
    response = s3_client.put_object(
        Bucket="openai-files",
        Key=f"batch_input_{int(time.time())}.jsonl",
        Body=jsonl_content.encode(),
        ContentType="application/jsonl",
    )

    # Extract file ID from ETag header
    file_id = response.get("ETag", "").strip('"')
    print(f"Uploaded file ID: {file_id}")
    ```
  </Tab>
