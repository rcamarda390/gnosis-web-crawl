---
title: "Bedrock Integration: HEAD /bedrock/files/{bucket}/{key}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bedrock Integration: HEAD /bedrock/files/{bucket}/{key}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration.md
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration-3.md
---

# Bedrock Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bedrock Integration: HEAD /bedrock/files/{bucket}/{key}.

## HEAD /bedrock/files/{bucket}/{key}

S3-compatible HeadObject

Returns S3 metadata headers (ETag, Content-Length, etc.) without a body.

Operation ID: bedrockS3HeadObject. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### HEAD /bedrock/files/{bucket}/{key}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| bucket | path | yes | string | Bucket name. |
| key | path | yes | string | Object key ({key:*} wildcard). |
| x-model-provider | header | no | string | Optional provider override; defaults to bedrock. |

### HEAD /bedrock/files/{bucket}/{key}: responses

Response 200: Empty body with object metadata headers.

Response 404: Object not found (empty body).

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
