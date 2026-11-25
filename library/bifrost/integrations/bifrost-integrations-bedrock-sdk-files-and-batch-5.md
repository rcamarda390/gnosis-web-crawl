---
title: "Files and Batch API: Create a Batch Job"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: Create a Batch Job."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch-4.md
  - by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch-6.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: Create a Batch Job.

## Create a Batch Job

> [tab] Bedrock Provider
>
> ```python theme={null}
> import boto3
> import time
>
> def add_bedrock_header(request, **kwargs):
>     request.headers["x-model-provider"] = "bedrock"
>
> bedrock_client = boto3.client(
>     "bedrock",
>     region_name="us-west-2",
>     endpoint_url="http://localhost:8080/bedrock",
> )
> bedrock_client.meta.events.register("before-send", add_bedrock_header)
>
> # Configuration
> s3_bucket = "your-s3-bucket"
> model_id = "anthropic.claude-3-sonnet-20240229-v1:0"
>
> # Input/output URIs (file should already be uploaded)
> input_uri = f"s3://{s3_bucket}/bifrost-batch-input/batch_input.jsonl"
> output_uri = f"s3://{s3_bucket}/bifrost-batch-output/"
>
> # Create batch job
> response = bedrock_client.create_model_invocation_job(
>     jobName=f"bifrost-batch-{int(time.time())}",
>     modelId=model_id,
>     inputDataConfig={
>         "s3InputDataConfig": {
>             "s3Uri": input_uri,
>             "s3InputFormat": "JSONL"
>         }
>     },
>     outputDataConfig={
>         "s3OutputDataConfig": {
>             "s3Uri": output_uri
>         }
>     },
>     tags=[
>         {"key": "endpoint", "value": "/v1/chat/completions"},
>         {"key": "source", "value": "bifrost-docs"},
>     ],
> )
>
> job_arn = response["jobArn"]
> print(f"Created batch job: {job_arn}")
> ```

## Create a Batch Job (cont. 1)

> [tab] OpenAI Provider
>
> > [!NOTE]
> >
> > No S3 or IAM configuration required. Files are stored in OpenAI's native storage. The S3 URIs are routing identifiers used by Bifrost.
>
> ```python theme={null}
> import boto3
> import time
>
> def add_openai_header(request, **kwargs):
>     request.headers["x-model-provider"] = "openai"
>
> bedrock_client = boto3.client(
>     "bedrock",
>     region_name="us-west-2",
>     endpoint_url="http://localhost:8080/bedrock",
> )
> bedrock_client.meta.events.register("before-send", add_openai_header)
>
> # Configuration (no S3 bucket or IAM role needed)
> model_id = "gpt-4o-mini"
> file_id = "file-abc123"  # File ID from upload step
>
> # Create batch job
> response = bedrock_client.create_model_invocation_job(
>     jobName=f"openai-batch-{int(time.time())}",
>     modelId=model_id,
>     roleArn="not-required-for-openai",
>     inputDataConfig={
>         "s3InputDataConfig": {
>             "s3Uri": f"s3://openai-files/{file_id}",  # Routing identifier
>             "s3InputFormat": "JSONL"
>         }
>     },
>     outputDataConfig={
>         "s3OutputDataConfig": {
>             "s3Uri": "s3://openai-output/"
>         }
>     },
>     tags=[
>         {"key": "endpoint", "value": "/v1/chat/completions"},
>         {"key": "file_id", "value": file_id},
>     ],
> )
>
> job_arn = response["jobArn"]
> print(f"Created OpenAI batch job: {job_arn}")
> ```
