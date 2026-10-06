---
title: "Files and Batch API: Delete a File"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API: Delete a File."
relates_to: ["bifrost-integrations-bedrock-sdk-files-and-batch", "bifrost-integrations-bedrock-sdk-files-and-batch-4", "bifrost-integrations-bedrock-sdk-files-and-batch-6"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API: Delete a File.

## Delete a File

```python theme={null}
import boto3

def add_provider_header(request, **kwargs):
    request.headers["x-model-provider"] = "bedrock"

s3_client = boto3.client(
    "s3",
    region_name="us-west-2",
    endpoint_url="http://localhost:8080/bedrock/files",
)
s3_client.meta.events.register("before-send", add_provider_header)

# Delete file
# For OpenAI/Gemini: use any bucket name, file_id from upload
s3_bucket = "your-s3-bucket"
s3_key = "bifrost-batch-input/batch_input.jsonl"
file_id = "abc123"

s3_client.delete_object(
    Bucket=s3_bucket,
    Key=s3_key,
    IfMatch=file_id
)

print(f"Deleted file: {s3_key}")
```

## Download File Content

<Note>
  File content download is **only supported for Bedrock**. For OpenAI and Gemini, use their native SDKs to download file content.
</Note>

```python theme={null}
import boto3

def add_provider_header(request, **kwargs):
    request.headers["x-model-provider"] = "bedrock"

s3_client = boto3.client(
    "s3",
    region_name="us-west-2",
    endpoint_url="http://localhost:8080/bedrock/files",
)
s3_client.meta.events.register("before-send", add_provider_header)

# Download file content (Bedrock only)
s3_bucket = "your-s3-bucket"
s3_key = "bifrost-batch-input/batch_input.jsonl"
file_id = "abc123"

response = s3_client.get_object(
    Bucket=s3_bucket,
    Key=s3_key,
    IfMatch=file_id
)

content = response["Body"].read().decode("utf-8")
print(f"File content:\n{content}")
```

***

## Batch API

The Bedrock Batch API uses `create_model_invocation_job` and related methods.

## Create a Batch Job

<Tabs group="provider">
  <Tab title="Bedrock Provider">
    ```python theme={null}
    import boto3
    import time

    def add_bedrock_header(request, **kwargs):
        request.headers["x-model-provider"] = "bedrock"

    bedrock_client = boto3.client(
        "bedrock",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock",
    )
    bedrock_client.meta.events.register("before-send", add_bedrock_header)

    # Configuration
    s3_bucket = "your-s3-bucket"
    model_id = "anthropic.claude-3-sonnet-20240229-v1:0"

    # Input/output URIs (file should already be uploaded)
    input_uri = f"s3://{s3_bucket}/bifrost-batch-input/batch_input.jsonl"
    output_uri = f"s3://{s3_bucket}/bifrost-batch-output/"

    # Create batch job
    response = bedrock_client.create_model_invocation_job(
        jobName=f"bifrost-batch-{int(time.time())}",
        modelId=model_id,
        inputDataConfig={
            "s3InputDataConfig": {
                "s3Uri": input_uri,
                "s3InputFormat": "JSONL"
            }
        },
        outputDataConfig={
            "s3OutputDataConfig": {
                "s3Uri": output_uri
            }
        },
        tags=[
            {"key": "endpoint", "value": "/v1/chat/completions"},
            {"key": "source", "value": "bifrost-docs"},
        ],
    )

    job_arn = response["jobArn"]
    print(f"Created batch job: {job_arn}")
    ```
  </Tab>

  <Tab title="OpenAI Provider">
    <Note>
      **No S3 or IAM configuration required.** Files are stored in OpenAI's native storage. The S3 URIs are routing identifiers used by Bifrost.
    </Note>
