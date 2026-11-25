---
title: "Files and Batch API: Create a Batch Job (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: Create a Batch Job (cont. 2)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch-5.md
  - by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch-7.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: Create a Batch Job (cont. 2).

## Create a Batch Job (cont. 2)

> [tab] Gemini Provider
>
> > [!NOTE]
> >
> > No S3 or IAM configuration required. Files are stored in Google Cloud Storage. The S3 URIs are routing identifiers used by Bifrost.
>
> ```python theme={null}
> import boto3
> import time
>
> def add_gemini_header(request, **kwargs):
>     request.headers["x-model-provider"] = "gemini"
>
> bedrock_client = boto3.client(
>     "bedrock",
>     region_name="us-west-2",
>     endpoint_url="http://localhost:8080/bedrock",
> )
> bedrock_client.meta.events.register("before-send", add_gemini_header)
>
> # Configuration (no S3 bucket or IAM role needed)
> model_id = "gemini-1.5-flash"
> file_id = "file-xyz789"  # File ID from upload step
>
> # Create batch job
> response = bedrock_client.create_model_invocation_job(
>     jobName=f"gemini-batch-{int(time.time())}",
>     modelId=model_id,
>     roleArn="not-required-for-gemini",
>     inputDataConfig={
>         "s3InputDataConfig": {
>             "s3Uri": f"s3://gemini-files/{file_id}",  # Routing identifier
>             "s3InputFormat": "JSONL"
>         }
>     },
>     outputDataConfig={
>         "s3OutputDataConfig": {
>             "s3Uri": "s3://gemini-output/"
>         }
>     },
> )
>
> job_arn = response["jobArn"]
> print(f"Created Gemini batch job: {job_arn}")
> ```

> [!NOTE]
>
> Anthropic Note: Anthropic prefers inline batch requests rather than file-based batching. When targeting Anthropic from the Bedrock SDK, consider using the [Anthropic SDK](by-subject/bifrost/integrations/bifrost-integrations-anthropic-sdk-files-and-batch.md) directly for better compatibility.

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

## Retrieve Batch Job Status

```python theme={null}
import boto3

def add_provider_header(request, **kwargs):
    request.headers["x-model-provider"] = "bedrock"

bedrock_client = boto3.client(
    "bedrock",
    region_name="us-west-2",
    endpoint_url="http://localhost:8080/bedrock",
)
bedrock_client.meta.events.register("before-send", add_provider_header)

# Get batch job status
job_arn = "arn:aws:bedrock:us-west-2:123456789:model-invocation-job/abc123"

response = bedrock_client.get_model_invocation_job(jobIdentifier=job_arn)

print(f"Job ARN: {response['jobArn']}")
print(f"Job Name: {response['jobName']}")
print(f"Status: {response['status']}")
print(f"Model ID: {response['modelId']}")

if response["status"] == "Completed" and "statistics" in response:
    stats = response["statistics"]
    print(f"Total Records: {stats.get('totalRecordCount', 'N/A')}")
    print(f"Successful: {stats.get('successfulRecordCount', 'N/A')}")
    print(f"Failed: {stats.get('failedRecordCount', 'N/A')}")
```

## Stop a Batch Job

```python theme={null}
import boto3

def add_provider_header(request, **kwargs):
    request.headers["x-model-provider"] = "bedrock"

bedrock_client = boto3.client(
    "bedrock",
    region_name="us-west-2",
    endpoint_url="http://localhost:8080/bedrock",
)
bedrock_client.meta.events.register("before-send", add_provider_header)

# Stop batch job
job_arn = "arn:aws:bedrock:us-west-2:123456789:model-invocation-job/abc123"

bedrock_client.stop_model_invocation_job(jobIdentifier=job_arn)

print(f"Stopped job: {job_arn}")
```
