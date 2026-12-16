---
title: "OpenAI Integration: POST /openai/v1/files"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/files."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-80.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-82.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/files.

## POST /openai/v1/files

Upload file (OpenAI format)

Uploads a file for use with batch processing or other features.

Note: This endpoint also works without the /v1 prefix (e.g., /openai/files).

Operation ID: openaiUploadFile. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /openai/v1/files: request body

Required: yes.

Content type: multipart/form-data. Schema: object

- file: string (binary), required. File to upload
- purpose: string, required. Purpose of the file. One of: assistants, assistants_output, batch, batch_output, fine-tune, fine-tune-results, vision, user_data, evals
- provider: string. Provider for file storage
- storage_config: object. Storage configuration for cloud storage backends
  - s3: object. AWS S3 storage configuration
    - bucket: string. S3 bucket name
    - region: string. AWS region
    - prefix: string. Path prefix for stored files
  - gcs: object. Google Cloud Storage configuration
    - bucket: string. GCS bucket name
    - project: string. GCP project ID
    - prefix: string. Path prefix for stored files

## POST /openai/v1/files: responses

Response 200: Successful response

Content type: application/json. Schema: FileUploadResponse

- id: string
- object: string
- bytes: integer (int64)
- created_at: integer (int64)
- filename: string
- purpose: string. One of: batch, assistants, fine-tune, vision, batch_output, user_data, responses, evals
- status: string. One of: uploaded, processed, processing, error, deleted
- status_details: string
- expires_at: integer (int64)
- storage_backend: string
- storage_uri: string
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
  - pricing_request_type: string. Request type used for pricing, when it differs from request_type
  - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - model: string. Model sent to that provider
    - key: string. Name of the stored key used, never its ID or secret
    - resolved_key_alias: ResolvedKeyAlias. Set only when the requested model matched a model alias on the key
      - model_id: string, required. Model ID sent to the provider
      - model_name: string. Canonical model name, used for pricing and logs
      - model_family: string. Resolved model family
    - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
