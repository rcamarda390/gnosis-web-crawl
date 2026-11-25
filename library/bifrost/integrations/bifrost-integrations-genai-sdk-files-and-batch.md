---
title: "Files and Batch API"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch-2.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API.

> Upload files and create batch jobs for asynchronous processing using the Google GenAI SDK through Bifrost across multiple providers.

## Overview

Bifrost supports the Google GenAI Files API and Batch API with cross-provider routing. This means you can use the Google GenAI SDK to manage files and batch jobs across multiple providers including Gemini, OpenAI, Anthropic, and Bedrock.

The provider is specified using the x-model-provider header in HttpOptions.

> [!NOTE]
>
> Bedrock Limitation: Bedrock batch operations require file-based input with S3 storage, which is not fully supported via the GenAI SDK's batch API. For Bedrock batch operations, use the [Bedrock SDK](by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch.md) directly.

## Gemini Provider (Default)

```python theme={null}
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(
    api_key="<YOUR-GEMINI-API-KEY>", # replace with gemini api key here
    http_options=HttpOptions(base_url="http://localhost:8080/genai")
)
```

## Cross-Provider Client Setup

To route requests to different providers, add the x-model-provider header:

> [tab] Gemini Provider (Default)
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions
>
> client = genai.Client(
>     api_key="<YOUR-GEMINI-API-KEY>", # replace with your gemini api key here.
>     http_options=HttpOptions(
>         base_url="http://localhost:8080/genai",
>         headers={"x-model-provider": "gemini"}
>     )
> )
> ```

> [tab] OpenAI Provider
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions
>
> client = genai.Client(
>     api_key="<YOUR-OPENAI-API-KEY>", # replace with your OpenAI API key here.
>     http_options=HttpOptions(
>         base_url="http://localhost:8080/genai",
>         headers={"x-model-provider": "openai"}
>     )
> )
> ```

> [tab] Anthropic Provider
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions
>
> client = genai.Client(
>     api_key="<YOUR-ANTHROPIC-API-KEY>", # replace with your Anthropic api key here.
>     http_options=HttpOptions(
>         base_url="http://localhost:8080/genai",
>         headers={"x-model-provider": "anthropic"}
>     )
> )
> ```
>
> > [!NOTE]
> >
> > Anthropic batch operations use inline requests. File uploads for batch processing are not supported for Anthropic.

> [tab] Bedrock Provider
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions
>
> client = genai.Client(
>     api_key="<YOUR-BEDROCK-API-KEY>",  # Replace with your actual Bedrock API key.
>     http_options=HttpOptions(
>         base_url="http://localhost:8080/genai",
>         headers={"x-model-provider": "bedrock"}
>     )
> )
> ```
>
> > [!WARNING]
> >
> > Bedrock requires S3-based file storage for batch operations. Use the [Bedrock SDK](by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch.md) for full batch support.

## Helper Function for Provider-Specific Clients

```python theme={null}
from google import genai
from google.genai.types import HttpOptions

def get_provider_client(provider: str, bifrost_virtual_key: str):
    """Create GenAI client with x-model-provider header"""
    return genai.Client(
        api_key=bifrost_virtual_key,
        http_options=HttpOptions(
            base_url="http://localhost:8080/genai",
            headers={"x-model-provider": provider}
        )
    )

# Usage
gemini_client = get_provider_client("gemini", "<YOUR-BIFROST-VIRTUAL-KEY>")
openai_client = get_provider_client("openai", "<YOUR-BIFROST-VIRTUAL-KEY>")
```

## Files API

Files are managed through the client.files namespace.
