---
title: "Files and Batch API: Create a Batch Job (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API: Create a Batch Job (cont. 1)."
relates_to: ["bifrost-integrations-bedrock-sdk-files-and-batch", "bifrost-integrations-bedrock-sdk-files-and-batch-5", "bifrost-integrations-bedrock-sdk-files-and-batch-7"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API: Create a Batch Job (cont. 1).

## Create a Batch Job (cont. 1)

    ```python theme={null}
    import boto3
    import time

    def add_openai_header(request, **kwargs):
        request.headers["x-model-provider"] = "openai"

    bedrock_client = boto3.client(
        "bedrock",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock",
    )
    bedrock_client.meta.events.register("before-send", add_openai_header)

    # Configuration (no S3 bucket or IAM role needed)
    model_id = "gpt-4o-mini"
    file_id = "file-abc123"  # File ID from upload step

    # Create batch job
    response = bedrock_client.create_model_invocation_job(
        jobName=f"openai-batch-{int(time.time())}",
        modelId=model_id,
        roleArn="not-required-for-openai",
        inputDataConfig={
            "s3InputDataConfig": {
                "s3Uri": f"s3://openai-files/{file_id}",  # Routing identifier
                "s3InputFormat": "JSONL"
            }
        },
        outputDataConfig={
            "s3OutputDataConfig": {
                "s3Uri": "s3://openai-output/"
            }
        },
        tags=[
            {"key": "endpoint", "value": "/v1/chat/completions"},
            {"key": "file_id", "value": file_id},
        ],
    )

    job_arn = response["jobArn"]
    print(f"Created OpenAI batch job: {job_arn}")
    ```
  </Tab>

  <Tab title="Gemini Provider">
    <Note>
      **No S3 or IAM configuration required.** Files are stored in Google Cloud Storage. The S3 URIs are routing identifiers used by Bifrost.
    </Note>

## Create a Batch Job (cont. 2)

    ```python theme={null}
    import boto3
    import time

    def add_gemini_header(request, **kwargs):
        request.headers["x-model-provider"] = "gemini"

    bedrock_client = boto3.client(
        "bedrock",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock",
    )
    bedrock_client.meta.events.register("before-send", add_gemini_header)

    # Configuration (no S3 bucket or IAM role needed)
    model_id = "gemini-1.5-flash"
    file_id = "file-xyz789"  # File ID from upload step

    # Create batch job
    response = bedrock_client.create_model_invocation_job(
        jobName=f"gemini-batch-{int(time.time())}",
        modelId=model_id,
        roleArn="not-required-for-gemini",
        inputDataConfig={
            "s3InputDataConfig": {
                "s3Uri": f"s3://gemini-files/{file_id}",  # Routing identifier
                "s3InputFormat": "JSONL"
            }
        },
        outputDataConfig={
            "s3OutputDataConfig": {
                "s3Uri": "s3://gemini-output/"
            }
        },
    )

    job_arn = response["jobArn"]
    print(f"Created Gemini batch job: {job_arn}")
    ```
  </Tab>
</Tabs>

<Note>
  **Anthropic Note:** Anthropic prefers inline batch requests rather than file-based batching. When targeting Anthropic from the Bedrock SDK, consider using the [Anthropic SDK](../anthropic-sdk/files-and-batch) directly for better compatibility.
</Note>

## List Batch Jobs

```python theme={null}
import boto3

def add_provider_header(request, **kwargs):
    request.headers["x-model-provider"] = "bedrock"  # or "gemini"

bedrock_client = boto3.client(
    "bedrock",
    region_name="us-west-2",
    endpoint_url="http://localhost:8080/bedrock",
)
bedrock_client.meta.events.register("before-send", add_provider_header)

# List batch jobs
response = bedrock_client.list_model_invocation_jobs(maxResults=10)

if "invocationJobSummaries" in response:
    for job in response["invocationJobSummaries"]:
        print(f"Job ARN: {job['jobArn']}")
        print(f"Job Name: {job['jobName']}")
        print(f"Status: {job['status']}")
        print(f"Model ID: {job.get('modelId', 'N/A')}")
        print("---")
```
