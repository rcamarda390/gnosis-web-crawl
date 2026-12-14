---
title: "Azure: Request Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: Request Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-7.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-9.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: Request Parameters.

## Request Parameters

| Parameter | Azure Handling |
| - | - |
| input | Direct pass-through |
| model | Mapped to deployment |
| dimensions | Direct pass-through (when supported) |

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/embeddings \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "text-embedding-3-small",
>     "input": ["text to embed"],
>     "deployment": "my-embedding-deployment"
>   }' \
>   -H "api-key: YOUR_AZURE_API_KEY"
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.EmbeddingRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostEmbeddingRequest{
>     Provider: schemas.Azure,
>     Model:    "text-embedding-3-small",
>     Input: []schemas.EmbeddingContent{
> {{Type: schemas.EmbeddingContentPartTypeText, Text: schemas.Ptr("text to embed")}},
>     },
> })
> ```

## Response Conversion

Embeddings response is passed through directly from Azure OpenAI with standard format:

```json theme={null}
{
  "data": [
    {
      "object": "embedding",
      "embedding": [0.1234, -0.5678, ...],
      "index": 0
    }
  ],
  "model": "text-embedding-3-small",
  "usage": {
    "prompt_tokens": 10,
    "total_tokens": 10
  }
}
```

## 4. Files API

Files operations are supported for OpenAI models only.

## Supported Operations

| Operation | Support |
| - | - |
| Upload | ✅ |
| List | ✅ |
| Retrieve | ✅ |
| Delete | ✅ |
| Get Content | ✅ |

Files are stored in Azure and can be used with batch operations.

## Batch API

Batch jobs run on Azure OpenAI's Batch API (/openai/v1/batches) and work with OpenAI models only. Each model you batch needs a deployment of the Global Batch or Data Zone Batch type in your Azure resource. A standard deployment rejects batch rows.

A batch request has no model to route on, so name the provider on every call:

* On Bifrost's own /v1/batches routes, add ?provider=azure to every call. Create also accepts the x-model-provider: azure header instead, but list, retrieve, cancel and results read only the query parameter and return 400 without it.
* With the OpenAI SDK pointed at /openai, pass extra_body={"provider": "azure"} on create and extra_query={"provider": "azure"} on list, retrieve and cancel. A query parameter on create is ignored there. Requests from the AzureOpenAI client, or sent under /azure/openai/, route to Azure without either.

| Operation | Support | Endpoint |
| - | - | - |
| Create | ✅ | POST /v1/batches |
| List | ✅ | GET /v1/batches |
| Retrieve | ✅ | GET /v1/batches/{batch_id} |
| Cancel | ✅ | POST /v1/batches/{batch_id}/cancel |
| Results | ✅ | GET /v1/batches/{batch_id}/results |
| Delete | ❌ | - |

Azure has no operation that deletes a batch, and neither does the OpenAI Batch API it follows. Bifrost has no delete route for Azure batches, and a Go SDK BatchDeleteRequest to Azure returns an unsupported-operation error. To clean up a file-based batch, delete its input, output and error files with DELETE /v1/files/{file_id}?provider=azure. That route only reaches Azure's Files API, so for an input_blob batch, remove the input blob and the output and error blobs in your storage account through Azure Blob Storage.
