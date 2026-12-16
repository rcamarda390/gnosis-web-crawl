---
title: "Bedrock Integration"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Bedrock Integration."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-bedrock-integration-2.md
---

# Bedrock Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#bedrock-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Bedrock Integration.

AWS Bedrock compatible API endpoints (/bedrock/*)

Operations: 14.

## GET /bedrock/files/{bucket}

S3-compatible ListObjectsV2

Lists objects in a bucket using S3 ListObjectsV2 semantics. Supports
the prefix and max-keys query parameters used by boto3.

Operation ID: bedrockS3ListObjects. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /bedrock/files/{bucket}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| bucket | path | yes | string | Bucket name. |
| prefix | query | no | string | Filter keys by prefix. |
| max-keys | query | no | integer | Maximum number of keys to return. |
| x-model-provider | header | no | string | Optional provider override; defaults to bedrock. |

### GET /bedrock/files/{bucket}: responses

Response 200: ListObjectsV2 result (S3 XML or JSON, depending on provider).

Content type: application/xml. Schema: string
Content type: application/json. Schema: object

Response 500: Internal error returned as S3 XML.. Schema: string

## GET /bedrock/files/{bucket}/{key}

S3-compatible GetObject

Retrieves raw object bytes from the Bifrost file store.

Operation ID: bedrockS3GetObject. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /bedrock/files/{bucket}/{key}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| bucket | path | yes | string | Bucket name. |
| key | path | yes | string | Object key ({key:*} wildcard). |
| x-model-provider | header | no | string | Optional provider override; defaults to bedrock. |

### GET /bedrock/files/{bucket}/{key}: responses

Response 200: Raw object content.

Content type: application/octet-stream. Schema: string (binary)

Response 404: Object not found (S3 XML error).. Schema: string

## PUT /bedrock/files/{bucket}/{key}

S3-compatible PutObject

Uploads an object to the Bifrost file store using S3 PutObject semantics.
The response is empty with an ETag header, mirroring native S3.

Operation ID: bedrockS3PutObject. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### PUT /bedrock/files/{bucket}/{key}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| bucket | path | yes | string | Bucket name. |
| key | path | yes | string | Object key. Supports /-separated nested keys ({key:*} wildcard). |
| x-model-provider | header | no | string | Optional provider override; defaults to bedrock. |

### PUT /bedrock/files/{bucket}/{key}: request body

Required: yes.

Content type: application/octet-stream. Schema: string (binary)
Raw object bytes.

### PUT /bedrock/files/{bucket}/{key}: responses

Response 200: Object stored. Empty body with ETag response header.

Response 500: Internal error returned as S3 XML.. Schema: string

## DELETE /bedrock/files/{bucket}/{key}

S3-compatible DeleteObject

Deletes an object from the Bifrost file store.

Operation ID: bedrockS3DeleteObject. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### DELETE /bedrock/files/{bucket}/{key}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| bucket | path | yes | string | Bucket name. |
| key | path | yes | string | Object key ({key:*} wildcard). |
| x-model-provider | header | no | string | Optional provider override; defaults to bedrock. |

### DELETE /bedrock/files/{bucket}/{key}: responses

Response 200: Object deleted. Empty body.

Response 500: Internal error returned as S3 XML.. Schema: string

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
