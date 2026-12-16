---
title: "Bedrock Integration: GET /bedrock/model-invocation-job/{job_arn}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bedrock Integration: GET /bedrock/model-invocation-job/{job_arn}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration.md
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration-2.md
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration-4.md
---

# Bedrock Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bedrock Integration: GET /bedrock/model-invocation-job/{job_arn}.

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

## POST /bedrock/model-invocation-job/{job_arn}/stop

Cancel batch inference job (Bedrock format)

Stops a batch inference job using AWS Bedrock format.

Operation ID: bedrockCancelBatchJob. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /bedrock/model-invocation-job/{job_arn}/stop: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| job_arn | path | yes | string | Bedrock job ARN to stop (URL-encoded). For non-Bedrock providers, the arn:aws:bedrock:us-east-1:444444444444:batch: prefix is stripped automatically before routing. |
| x-model-provider | header | no | string | Optional provider override for cross-provider batch routing. |

### POST /bedrock/model-invocation-job/{job_arn}/stop: responses

Response 200: Successful response

Content type: application/json. Schema: object

- jobArn: string
- status: string

Response 400: Bad request. Schema: BedrockError

Response 500: Internal server error. Schema: BedrockError

## GET /bedrock/model-invocation-jobs

List batch inference jobs (Bedrock format)

Lists batch inference jobs using AWS Bedrock format.

Operation ID: bedrockListBatchJobs. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /bedrock/model-invocation-jobs: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| maxResults | query | no | integer | Maximum number of results to return |
| nextToken | query | no | string | Token for pagination |
| statusEquals | query | no | string | Filter by status One of: Submitted, InProgress, Completed, Failed, Stopping, Stopped, PartiallyCompleted, Expired, Validating, Scheduled |
| nameContains | query | no | string | Filter by job name containing this string |
| x-model-provider | header | no | string | Optional provider override for cross-provider batch routing. |

### GET /bedrock/model-invocation-jobs: responses

Response 200: Successful response

Content type: application/json. Schema: object

- invocationJobSummaries: array of object
  - jobArn: string
  - jobName: string
  - modelId: string
  - status: string
  - submitTime: string (date-time)
  - lastModifiedTime: string (date-time)
  - endTime: string (date-time)
  - message: string
- nextToken: string

Response 400: Bad request. Schema: BedrockError

Response 500: Internal server error. Schema: BedrockError

## POST /bedrock/model/{modelId}/converse

Converse with model (Bedrock format)

Sends messages to a model using AWS Bedrock Converse API format.

Operation ID: bedrockConverse. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.
