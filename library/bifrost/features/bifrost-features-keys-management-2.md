---
title: "Load Balance: Deployment Mapping (Azure & Bedrock)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/keys-management.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Load Balance: Deployment Mapping (Azure & Bedrock)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-keys-management.md
  - by-subject/bifrost/features/bifrost-features-keys-management-3.md
---

# Load Balance

> Source: https://docs.getbifrost.ai/features/keys-management.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Load Balance: Deployment Mapping (Azure & Bedrock).

## Deployment Mapping (Azure & Bedrock)

For cloud providers with deployment-based routing, Bifrost validates deployment availability:

Azure:

* Keys must have deployment mappings for specific models
* Deployment name maps to actual Azure deployment identifier
* Missing deployment excludes key from selection

AWS Bedrock:

* Supports model profiles and direct model access
* Deployment mappings enable inference profile routing
* ARN configuration determines URL formation

Deployment Validation Process:

1. Check if provider uses deployments (Azure/Bedrock)
2. Verify deployment exists for requested model
3. Exclude keys without proper deployment mapping
4. Continue with standard weighted selection

## Custom Key Usage (By Name or ID)

Bifrost supports referencing a stored provider key by name or by ID instead of sending the raw secret. This can be useful when you want callers to reference logical key names or stable IDs and let the gateway resolve the actual secret from configured provider keys.

When both are provided, ID takes priority over name.

## By ID

* Header: send x-bf-api-key-id: <key-id> on the request. The gateway will look up the key with that ID.
* Context (Go SDK):

```go theme={null}
ctx := context.Background()
ctx = context.WithValue(ctx, schemas.BifrostContextKeyAPIKeyID, "key-uuid-1234")
```

## By Name

* Header: send x-bf-api-key: <key-name> on the request. The gateway will look up the named key and use its secret for the upstream provider call.
* Context (Go SDK):

```go theme={null}
ctx := context.Background()
ctx = context.WithValue(ctx, schemas.BifrostContextKeyAPIKeyName, "openai-key-1")
```

Note: Both mechanisms reference a stored key (not the raw secret). The gateway resolves the key against configured provider keys and applies model allowlists, denylists, and deployment mapping. When an explicit key ID or name is supplied, weighted selection is bypassed and the referenced key is used directly. The pin applies only to the first provider of the chain, its retries included, a key pinned by a routing rule takes its place, and a direct key takes precedence over both; see [API key selection](by-subject/bifrost/providers/bifrost-providers-request-options.md).

```bash theme={null}
# Example: request referencing a stored key name that doesn't exist
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-api-key: non_existant_key" \
  -d '{
    "model": "anthropic/claude-haiku-4-5",
    "messages": [{"role": "user", "content": "Hello, Bifrost!"}]
  }'
```

Response (example):

```json theme={null}
{"is_bifrost_error":false,"error":{"error":"no key found with name \"non_existant_key\" for provider: anthropic","message":"no key found with name \"non_existant_key\" for provider: anthropic"},"extra_fields":{"provider":"anthropic","model_requested":"claude-haiku-4-5","request_type":"chat_completion"}}
```

## Example: request referencing a stored key name that exists but no configured keys support the requested model

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-api-key: key_with_model_disabled" \
  -d '{
    "model": "anthropic/claude-sonnet-4-5",
    "messages": [{"role": "user", "content": "Hello, Bifrost!"}]
  }'
```

Response (example):

```json theme={null}
{"is_bifrost_error":false,"error":{"error":"no keys found that support model: claude-sonnet-4-5","message":"no keys found that support model: claude-sonnet-4-5"},"extra_fields":{"provider":"anthropic","model_requested":"claude-sonnet-4-5","request_type":"chat_completion"}}
```

Note: This is not a weighted selection, by providing a specific key name you are explicitly telling Bifrost which stored key to use, so weighted distribution is bypassed. The example above demonstrates the error returned when a referenced key name cannot be resolved.
