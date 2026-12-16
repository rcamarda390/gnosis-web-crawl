---
title: "Files: GET /v1/files/{file_id}/content"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#files
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Files: GET /v1/files/{file_id}/content."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-files.md
  - by-subject/bifrost-api/general/bifrost-api-files-10.md
---

# Files

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#files · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Files: GET /v1/files/{file_id}/content.

## GET /v1/files/{file_id}/content

Download file content

Downloads the content of a file.

Operation ID: getFileContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /v1/files/{file_id}/content: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| file_id | path | yes | string | The ID of the file |
| provider | query | yes | ModelProvider | The provider of the file One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox |

### GET /v1/files/{file_id}/content: responses

Response 200: Successful response

Content type: application/octet-stream. Schema: string (binary)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
