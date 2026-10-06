---
title: "Langchain SDK: BedrockRerank"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/langchain-sdk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Langchain SDK: BedrockRerank."
relates_to: ["bifrost-integrations-langchain-sdk", "bifrost-integrations-langchain-sdk-6"]
---

# Langchain SDK

> Source: https://docs.getbifrost.ai/integrations/langchain-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Langchain SDK: BedrockRerank.

## BedrockRerank

Pass a pre-built boto3 client. `BedrockRerank` aliases `endpoint_url` to `base_url` and its own client builder never picks it up, so it would otherwise call AWS directly.

```python theme={null}
import boto3
from langchain_aws import BedrockRerank

client = boto3.client(
    "bedrock-agent-runtime",
    region_name="us-west-2",
    endpoint_url="http://localhost:8080/langchain",
    aws_access_key_id="dummy-access-key",
    aws_secret_access_key="dummy-secret-key",
)

def add_bifrost_headers(request, **kwargs):
    """boto3 has no API key field, so the virtual key travels as a header"""
    request.headers.add_header("x-bf-vk", "<YOUR-BIFROST-VIRTUAL-KEY>")  # Replace with your actual Bifrost virtual key.

client.meta.events.register_first("before-sign.bedrock-agent-runtime.*", add_bifrost_headers)

bedrock_compressor = BedrockRerank(
    client=client,
    model_arn="bedrock/cohere.rerank-v3-5:0",
    region_name="us-west-2",
    top_n=2,
)

# Reuses the documents list from the CohereRerank example above.
compressed = bedrock_compressor.compress_documents(documents, "What is the capital of France?")
```

***

## Supported Features

The Langchain integration supports all features that are available in both the Langchain SDK and Bifrost core functionality. Your existing Langchain chains and workflows work seamlessly with Bifrost's enterprise features. 😄

***

## Next Steps

* **[Governance Features](../features/governance)** - Virtual keys and team management
* **[Semantic Caching](../features/semantic-caching)** - Intelligent response caching
* **[Configuration](../quickstart/README)** - Provider setup and API key management

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
