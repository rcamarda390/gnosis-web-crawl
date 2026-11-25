---
title: "Files and Batch API: List Batches (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: List Batches (cont. 2)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch-4.md
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch-6.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/openai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: List Batches (cont. 2).

## List Batches (cont. 2)

> This binding is on by default and is controlled by Restrict Provider Objects to the Creating Virtual Key under Settings > Security, or client.enforce_vk_object_ownership in config.json. Turned off, every virtual key reaches every object, list pages are not narrowed, and the checks above are skipped, including the refusals made without a config store; live sessions follow the same switch. Bifrost still records the creating key while it is off, so turning it back on also binds objects created in the meantime. An object whose creating key could not be written (the write is retried once, then logged) carries no creator and stays reachable to every key allowed on the provider. The change takes effect on the next request without a restart.
>
> A Gemini file named by its URI (https://generativelanguage.googleapis.com/v1beta/files/<id>) in a file or image block, or in the contents a cached content is created from, is checked as that file. Passthrough routes are checked too: the object a passthrough path addresses (for example /openai_passthrough/v1/files/<id>/content), and the files, containers and cached contents its JSON body names. A virtual key cannot list files, batches, containers, container files, videos or cached contents through a passthrough route, since the provider's raw page cannot be narrowed; it is refused with 403, and the gateway's own list routes show the key's objects. The items of an inline batch are checked the same way as a passthrough body, and a container a Responses code_interpreter tool asked the provider to create automatically belongs to the key that asked for it.

```python theme={null}
# List batches (specify provider)
response = client.batches.list(
    limit=10,
    extra_query={
        "provider": "bedrock",  # or "openai", "anthropic", "gemini"
        "model": "anthropic.claude-3-sonnet-20240229-v1:0",  # Required for bedrock
    }
)

for batch in response.data:
    print(f"Batch ID: {batch.id}, Status: {batch.status}")
```

## Retrieve Batch Status

```python theme={null}
# Retrieve batch status (specify provider)
batch_id = "batch-abc123"
batch = client.batches.retrieve(
    batch_id,
    extra_query={"provider": "bedrock"}  # or "openai", "anthropic", "gemini"
)

print(f"Batch ID: {batch.id}")
print(f"Status: {batch.status}")

if batch.request_counts:
    print(f"Total: {batch.request_counts.total}")
    print(f"Completed: {batch.request_counts.completed}")
    print(f"Failed: {batch.request_counts.failed}")
```

## Cancel a Batch

```python theme={null}
# Cancel batch (specify provider)
batch_id = "batch-abc123"
batch = client.batches.cancel(
    batch_id,
    extra_body={"provider": "bedrock"}  # or "openai", "anthropic", "gemini"
)

print(f"Batch ID: {batch.id}")
print(f"Status: {batch.status}")  # "cancelling" or "cancelled"
```
