---
title: "Passthrough: Azure Passthrough"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/passthrough.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Passthrough: Azure Passthrough."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough.md
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough-4.md
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough-6.md
---

# Passthrough

> Source: https://docs.getbifrost.ai/integrations/passthrough.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Passthrough: Azure Passthrough.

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

## GenAI Passthrough (Gemini)

> [tab] Python SDK
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions
>
> client = genai.Client(
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
>     http_options=HttpOptions(base_url="http://localhost:8080/genai_passthrough")
> )
>
> response = client.models.generate_content(
>     model="gemini-2.5-flash",
>     contents="hello from passthrough"
> )
>
> print(response.text)
> ```

> [tab] cURL
>
> ```bash theme={null}
> curl -X POST "http://localhost:8080/genai_passthrough/v1beta/models/gemini-2.5-flash:generateContent" \
>   -H "content-type: application/json" \
>   -H "x-goog-api-key: <YOUR-BIFROST-VIRTUAL-KEY>" \
>   -d '{
>     "contents":[{"parts":[{"text":"hello from passthrough"}]}]
>   }'
> ```
