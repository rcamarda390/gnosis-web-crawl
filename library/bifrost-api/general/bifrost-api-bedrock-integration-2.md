---
title: "Bedrock Integration: POST /bedrock/model-invocation-job"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bedrock Integration: POST /bedrock/model-invocation-job."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration.md
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration-3.md
---

# Bedrock Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bedrock Integration: POST /bedrock/model-invocation-job.

## POST /bedrock/model-invocation-job

Create batch inference job (Bedrock format)

Creates a batch inference job using AWS Bedrock format.
Routes to native Bedrock by default; set x-model-provider to route the
job to another provider (openai, gemini, etc.).

Operation ID: bedrockCreateBatchJob. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /bedrock/model-invocation-job: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-model-provider | header | no | string | Optional provider override for cross-provider batch routing. |

## POST /bedrock/model-invocation-job: request body

Required: yes.

Content type: application/json. Schema: BedrockBatchJobRequest

- modelId: string. Model ID for the batch job (optional, can be specified in request)
- jobName: string. Name for the batch job
- roleArn: string, required. IAM role ARN for the job
- inputDataConfig: object, required
  - s3InputDataConfig: object
    - s3Uri: string. S3 URI for input data
- outputDataConfig: object, required
  - s3OutputDataConfig: object
    - s3Uri: string. S3 URI for output data
- timeoutDurationInHours: integer. Timeout in hours
- tags: array of object
  - key: string
  - value: string

## POST /bedrock/model-invocation-job: responses

Response 200: Successful response

Content type: application/json. Schema: BedrockBatchJobResponse

- jobArn: string
- status: string. One of: Submitted, InProgress, Completed, Failed, Stopping, Stopped, PartiallyCompleted, Expired, Validating, Scheduled
- jobName: string
- modelId: string
- roleArn: string
- inputDataConfig: object
- outputDataConfig: object
- vpcConfig: object
  - securityGroupIds: array of string
  - subnetIds: array of string
- submitTime: string (date-time)
- lastModifiedTime: string (date-time)
- endTime: string (date-time)
- message: string
- clientRequestToken: string
- jobExpirationTime: string (date-time)
- timeoutDurationInHours: integer

Response 400: Bad request. Schema: BedrockError

Response 500: Internal server error. Schema: BedrockError

## GET /bedrock/model-invocation-job/{job_arn}

Retrieve batch inference job (Bedrock format)

Retrieves a batch inference job using AWS Bedrock format.

Operation ID: bedrockRetrieveBatchJob. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /bedrock/model-invocation-job/{job_arn}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| job_arn | path | yes | string | Bedrock job ARN (URL-encoded). For non-Bedrock providers, the arn:aws:bedrock:us-east-1:444444444444:batch: prefix is stripped automatically before routing. |
| x-model-provider | header | no | string | Optional provider override for cross-provider batch routing. |

### GET /bedrock/model-invocation-job/{job_arn}: responses

Response 200: Successful response

Content type: application/json. Schema: BedrockBatchJobResponse

- jobArn: string
- status: string. One of: Submitted, InProgress, Completed, Failed, Stopping, Stopped, PartiallyCompleted, Expired, Validating, Scheduled
- jobName: string
- modelId: string
- roleArn: string
- inputDataConfig: object
- outputDataConfig: object
- vpcConfig: object
  - securityGroupIds: array of string
  - subnetIds: array of string
- submitTime: string (date-time)
- lastModifiedTime: string (date-time)
- endTime: string (date-time)
- message: string
- clientRequestToken: string
- jobExpirationTime: string (date-time)
- timeoutDurationInHours: integer

Response 400: Bad request. Schema: BedrockError

Response 500: Internal server error. Schema: BedrockError
