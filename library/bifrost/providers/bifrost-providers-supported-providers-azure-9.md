---
title: "Azure: Create batch"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: Create batch."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-8.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-10.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: Create batch.

## Create batch

Name the batch's work in exactly one of three ways. Mixing a file or blob with inline requests returns 400.

| Parameter | Type | Notes |
| - | - | - |
| input_file_id | string | A JSONL file uploaded through the Files API with purpose: "batch" |
| requests | array | Inline [BatchRequestItem](https://github.com/maximhq/bifrost/blob/main/core/schemas/batch.go#L32) objects. Bifrost writes them to a JSONL file, uploads it with purpose: "batch", and creates the batch from that file |
| input_blob | string | URL of a JSONL file in Azure Blob Storage. Use it with output_folder |
| output_folder | object | {"url": "<blob container URL>"}, where Azure writes the output for an input_blob batch |
| endpoint | string | Target endpoint, such as /v1/chat/completions |
| completion_window | string | Defaults to 24h |
| metadata | object | Custom metadata. Azure does not accept it on input_blob batches |

The model in each row (in a JSONL file or in inline requests) is sent to Azure unchanged, so it must be the name of your batch deployment. Bifrost's deployments mapping is not applied to batch rows.

```bash theme={null}
curl -X POST "http://localhost:8080/v1/batches?provider=azure" \
  -H "Content-Type: application/json" \
  -d '{
    "endpoint": "/v1/chat/completions",
    "requests": [
      {
        "custom_id": "req-1",
        "method": "POST",
        "url": "/v1/chat/completions",
        "body": {
          "model": "gpt-4o-global-batch",
          "messages": [{"role": "user", "content": "Hello"}]
        }
      }
    ]
  }'
```

## List, retrieve and cancel

List pages through every Azure key on the provider, one key at a time, and accepts limit and after. Retrieve and cancel try each key until one finds the batch.

## Results

GET /v1/batches/{batch_id}/results reads the batch and downloads its output, from output_file_id through the Files API or from output_blob for blob batches. It then returns the parsed JSONL rows. The batch must be finished. Until Azure sets an output file or blob, the call returns an error.

## 5. Image Generation

Image Generation is supported for OpenAI models on Azure and uses the OpenAI-compatible format.

## Request Parameters

### Core Parameter Mapping

| Parameter | Azure Handling | Notes |
| - | - | - |
| model | Mapped to deployment_id | Deployment ID must be configured |
| prompt | Direct pass-through | Prompt text for image generation |
| All other params | Direct pass-through | Uses OpenAI format |

Azure uses the same conversion as OpenAI (see [OpenAI Image Generation](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md)):

* Model & Prompt: bifrostReq.Model → req.Model (mapped to deployment), bifrostReq.Prompt → req.Prompt
* Parameters: All other fields from bifrostReq are embedded directly into the request struct via struct embedding

### Configuration

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/images/generations \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "azure/dall-e-3",
>     "prompt": "A sunset over the mountains",
>     "size": "1024x1024",
>     "n": 1,
>     "deployment": "my-image-gen-deployment"
>   }' \
>   -H "api-key: YOUR_AZURE_API_KEY"
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ImageGenerationRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostImageGenerationRequest{
>     Provider: schemas.Azure,
>     Model:    "dall-e-3",
>     Input: &schemas.ImageGenerationInput{
>         Prompt: "A sunset over the mountains",
>     },
>     Params: &schemas.ImageGenerationParameters{
>         Size:    schemas.Ptr("1024x1024"),
>         N:       schemas.Ptr(1),
>     },
> })
> ```
