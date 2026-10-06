---
title: "Files and Batch API: Cross-Provider Client Setup (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API: Cross-Provider Client Setup (cont. 1)."
relates_to: ["bifrost-integrations-bedrock-sdk-files-and-batch", "bifrost-integrations-bedrock-sdk-files-and-batch-3"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API: Cross-Provider Client Setup (cont. 1).

## Cross-Provider Client Setup (cont. 1)

    ```python theme={null}
    import boto3

    def add_anthropic_header(request, **kwargs):
        request.headers["x-model-provider"] = "anthropic"

    # Note: File operations are NOT supported for Anthropic
    # Use Anthropic SDK with inline requests instead

    # Bedrock client for Anthropic (limited to non-batch operations)
    bedrock_client = boto3.client(
        "bedrock",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock",
    )
    bedrock_client.meta.events.register("before-send", add_anthropic_header)
    ```
  </Tab>

  <Tab title="Gemini Provider">
    ```python theme={null}
    import boto3

    def add_gemini_header(request, **kwargs):
        request.headers["x-model-provider"] = "gemini"

    # S3 client for Gemini files
    s3_client = boto3.client(
        "s3",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock/files",
    )
    s3_client.meta.events.register("before-send", add_gemini_header)

    # Bedrock client for Gemini batches
    bedrock_client = boto3.client(
        "bedrock",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock",
    )
    bedrock_client.meta.events.register("before-send", add_gemini_header)
    ```
  </Tab>
</Tabs>

## Helper Function for Provider-Specific Clients

```python theme={null}
import boto3

def create_provider_header_handler(provider: str):
    """Create a header handler function for a specific provider"""
    def add_provider_header(request, **kwargs):
        request.headers["x-model-provider"] = provider
    return add_provider_header

def get_provider_s3_client(provider: str):
    """Create S3 client with x-model-provider header"""
    client = boto3.client(
        "s3",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock/files",
    )
    client.meta.events.register("before-send", create_provider_header_handler(provider))
    return client

def get_provider_bedrock_client(provider: str):
    """Create Bedrock batch client with x-model-provider header"""
    client = boto3.client(
        "bedrock",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock",
    )
    client.meta.events.register("before-send", create_provider_header_handler(provider))
    return client
```

***

## Files API (S3-Compatible)

Files are managed through Bifrost's S3-compatible endpoint.
