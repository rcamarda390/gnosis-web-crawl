---
title: "Passthrough: Anthropic Passthrough"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/passthrough.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Passthrough: Anthropic Passthrough."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough.md
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough-4.md
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough-6.md
---

# Passthrough

> Source: https://docs.getbifrost.ai/integrations/passthrough.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Passthrough: Anthropic Passthrough.

## Anthropic Passthrough

> [tab] Python SDK
>
> ```python theme={null}
> import anthropic
>
> client = anthropic.Anthropic(
>     base_url="http://localhost:8080/anthropic_passthrough",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
> )
>
> response = client.messages.create(
>     model="claude-sonnet-4-20250514",
>     max_tokens=1024,
>     messages=[{"role": "user", "content": "hello from passthrough"}]
> )
>
> print(response.content[0].text)
> ```

> [tab] cURL
>
> ```bash theme={null}
> curl -X POST "http://localhost:8080/anthropic_passthrough/v1/messages" \
>   -H "content-type: application/json" \
>   -H "x-api-key: <YOUR-BIFROST-VIRTUAL-KEY>" \
>   -H "anthropic-version: 2023-06-01" \
>   -d '{
>     "model": "claude-sonnet-4-20250514",
>     "max_tokens": 1024,
>     "messages": [{"role":"user","content":"hello from passthrough"}]
>   }'
> ```

## Azure Passthrough

> [tab] Azure OpenAI SDK
>
> ```python theme={null}
> from openai import AzureOpenAI
>
> client = AzureOpenAI(
>     azure_endpoint="http://localhost:8080/azure_passthrough",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     api_version="2024-10-21",  # passed through as-is in the query string
> )
>
> response = client.chat.completions.create(
>     model="gpt-4o",  # your Azure deployment name
>     messages=[{"role": "user", "content": "hello from azure passthrough"}]
> )
>
> print(response.choices[0].message.content)
> ```

> [tab] OpenAI SDK
>
> ```python theme={null}
> from openai import OpenAI
>
> client = OpenAI(
>     base_url="http://localhost:8080/azure_passthrough/openai/v1/",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
> )
>
> response = client.responses.create(
>     model="gpt-4.1",  # your Azure deployment name
>     input="hello from azure passthrough",
> )
>
> print(response.output_text)
> ```

> [tab] Anthropic SDK (Anthropic on Azure)
>
> ```python theme={null}
> import anthropic
>
> client = anthropic.Anthropic(
>     base_url="http://localhost:8080/azure_passthrough",
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
> )
>
> response = client.messages.create(
>     model="claude-sonnet-4-20250514",
>     max_tokens=1024,
>     messages=[{"role": "user", "content": "hello from azure passthrough"}]
> )
>
> print(response.content[0].text)
> ```

> [tab] cURL
>
> ```bash theme={null}
> curl -X POST "http://localhost:8080/azure_passthrough/openai/deployments/gpt-4o/chat/completions?api-version=2025-04-01-preview" \
>   -H "content-type: application/json" \
>   -H "api-key: <YOUR-BIFROST-VIRTUAL-KEY>" \
>   -d '{
>     "messages": [{"role": "user", "content": "hello from azure passthrough"}]
>   }'
> ```

## Bedrock Passthrough

```bash theme={null}
curl -X POST "http://localhost:8080/bedrock_passthrough/knowledgebases/KB12345678/retrieve" \
  -H "Content-Type: application/json" \
  -d '{"retrievalQuery":{"text":"what is bifrost"}}'
```

```bash theme={null}
curl -X POST "http://localhost:8080/bedrock_passthrough/guardrail/gr1a2b3c4d5e/version/DRAFT/apply" \
  -H "Content-Type: application/json" \
  -d '{"source":"INPUT","content":[{"text":{"text":"hello"}}]}'
```

## SageMaker Passthrough

A TEI embeddings container on an endpoint:

```bash theme={null}
curl -X POST "http://localhost:8080/sagemaker_passthrough/endpoints/my-tei-endpoint/invocations" \
  -H "Content-Type: application/json" \
  -d '{"inputs":"what is bifrost"}'
```

A streaming response from an inference component:

```bash theme={null}
curl -N -X POST "http://localhost:8080/sagemaker_passthrough/endpoints/my-endpoint/inference-components/my-component/invocations-response-stream" \
  -H "Content-Type: application/json" \
  -d '{"inputs":"hi","parameters":{"max_new_tokens":64},"stream":true}'
```
