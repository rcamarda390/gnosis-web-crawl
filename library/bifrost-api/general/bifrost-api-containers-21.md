---
title: "Containers: GET /v1/containers/{container_id}/files/{file_id}/content"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#containers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Containers: GET /v1/containers/{container_id}/files/{file_id}/content."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-containers.md
  - by-subject/bifrost-api/general/bifrost-api-containers-20.md
---

# Containers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#containers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Containers: GET /v1/containers/{container_id}/files/{file_id}/content.

## GET /v1/containers/{container_id}/files/{file_id}/content

Download file content from a container

Downloads the content of a file from a container.

Operation ID: getContainerFileContent. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /v1/containers/{container_id}/files/{file_id}/content: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| container_id | path | yes | string | The ID of the container |
| file_id | path | yes | string | The ID of the file |
| provider | query | yes | ModelProvider | The provider of the container One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox |

### GET /v1/containers/{container_id}/files/{file_id}/content: responses

Response 200: Successful response

Content type: application/octet-stream. Schema: string (binary)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
