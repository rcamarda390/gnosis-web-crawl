---
title: "Files and Batch API"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API."
relates_to: ["bifrost-integrations-bedrock-sdk-files-and-batch-2"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/bedrock-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API.

> Manage S3-based files and batch inference jobs using the AWS Bedrock SDK (boto3) through Bifrost across multiple providers.

## Overview

Bifrost supports AWS Bedrock's Files and Batch APIs with **cross-provider routing**. This means you can use boto3 to manage files and batch jobs across multiple providers including Bedrock, OpenAI, and Gemini.

For Bedrock SDK:

* **Files** are managed through an S3-compatible API
* **Batches** are managed through the Bedrock service API
* **Provider routing** is done via the `x-model-provider` header

<Note>
  **Anthropic Limitation:** Anthropic does not support file upload via the S3-compatible API. For Anthropic batch operations, use the [Anthropic SDK](../anthropic-sdk/files-and-batch) with inline requests instead.
</Note>

***

## Default Bedrock Client

```python theme={null}
import boto3

# S3 client for file operations
s3_client = boto3.client(
    "s3",
    region_name="us-west-2",
    endpoint_url="http://localhost:8080/bedrock/files",
)

# Bedrock client for batch operations
bedrock_client = boto3.client(
    "bedrock",
    region_name="us-west-2",
    endpoint_url="http://localhost:8080/bedrock",
)
```

## Cross-Provider Client Setup

To route requests to different providers, add the `x-model-provider` header using boto3 events:

<Tabs group="provider">
  <Tab title="Bedrock Provider (Default)">
    ```python theme={null}
    import boto3

    def add_bedrock_header(request, **kwargs):
        request.headers["x-model-provider"] = "bedrock"

    # S3 client for Bedrock files
    s3_client = boto3.client(
        "s3",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock/files",
    )
    s3_client.meta.events.register("before-send", add_bedrock_header)

    # Bedrock client for batches
    bedrock_client = boto3.client(
        "bedrock",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock",
    )
    bedrock_client.meta.events.register("before-send", add_bedrock_header)
    ```
  </Tab>

  <Tab title="OpenAI Provider">
    ```python theme={null}
    import boto3

    def add_openai_header(request, **kwargs):
        request.headers["x-model-provider"] = "openai"

    # S3 client for OpenAI files
    s3_client = boto3.client(
        "s3",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock/files",
    )
    s3_client.meta.events.register("before-send", add_openai_header)

    # Bedrock client for OpenAI batches
    bedrock_client = boto3.client(
        "bedrock",
        region_name="us-west-2",
        endpoint_url="http://localhost:8080/bedrock",
    )
    bedrock_client.meta.events.register("before-send", add_openai_header)
    ```
  </Tab>

  <Tab title="Anthropic Provider">
    <Warning>
      Anthropic does not support S3-based file uploads. For Anthropic operations, use the [Anthropic SDK](../anthropic-sdk/files-and-batch) with inline batch requests instead.
    </Warning>
