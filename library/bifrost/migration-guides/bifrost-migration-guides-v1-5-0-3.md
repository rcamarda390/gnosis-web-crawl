---
title: "Migrating to v1.5.0: Breaking Change 7: Provider Keys API Separated"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v1.5.0: Breaking Change 7: Provider Keys API Separated."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-2.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-4.md
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v1.5.0: Breaking Change 7: Provider Keys API Separated.

## Breaking Change 7: Provider Keys API Separated

Provider key management now has dedicated endpoints. The keys field has been removed from all provider API requests and responses.

### What changed

| Before (v1.4.x) | After (v1.5.0) |
| - | - |
| GET /api/providers/{p} returns keys | keys field removed from provider response |
| POST /api/providers accepts keys | keys field ignored - create keys separately |
| PUT /api/providers/{p} accepts keys | keys field ignored - update keys via dedicated endpoints |

### New endpoints

| Method | Endpoint | Description |
| - | - | - |
| GET | /api/providers/{provider}/keys | List all keys |
| GET | /api/providers/{provider}/keys/{key_id} | Get a single key |
| POST | /api/providers/{provider}/keys | Create a key |
| PUT | /api/providers/{provider}/keys/{key_id} | Update a key |
| DELETE | /api/providers/{provider}/keys/{key_id} | Delete a key |

### How to update

Creating a provider with keys:

Before:

```bash theme={null}
curl -X POST localhost:8080/api/providers -d '{
  "provider": "openai",
  "keys": [{"name": "main", "value": "sk-..."}]
}'
```

After: Create provider first, then add keys:

```bash theme={null}
curl -X POST localhost:8080/api/providers -d '{"provider": "openai"}'
curl -X POST localhost:8080/api/providers/openai/keys -d '{"name": "main", "value": "sk-..."}'
```

Reading keys:

Before: curl localhost:8080/api/providers/openai | jq '.keys'

After: curl localhost:8080/api/providers/openai/keys | jq '.keys'

Updating / deleting keys:

Before: Bulk replace via provider update:

```bash theme={null}
curl -X PUT localhost:8080/api/providers/openai -d '{"keys": [{"id": "key-1", "value": "sk-new"}]}'
```

After: Individual key operations:

```bash theme={null}
curl -X PUT localhost:8080/api/providers/openai/keys/key-1 -d '{"name": "updated", "value": "sk-new"}'
curl -X DELETE localhost:8080/api/providers/openai/keys/key-2
```

## Breaking Change 8: Compat Plugin Restructured

The enable_litellm_fallbacks option has been removed and replaced with three granular options.

Before:

```json theme={null}
{ "compat": { "enable_litellm_fallbacks": true } }
```

After:

```json theme={null}
{
  "compat": {
    "convert_text_to_chat": true,
    "convert_chat_to_responses": true,
    "should_drop_params": true
  }
}
```

| Old option | New option | Description |
| - | - | - |
| enable_litellm_fallbacks | convert_text_to_chat | Text completion → chat completion fallback |
| *(new)* | convert_chat_to_responses | Chat completion → Responses API fallback |
| *(new)* | should_drop_params | Drop unsupported OpenAI-compatible params |

Response field changes:

| Field | Change |
| - | - |
| extra_fields.litellm_compat | Removed |
| extra_fields.dropped_compat_plugin_params | Added - lists params dropped by this plugin |
| extra_fields.converted_request_type | Added - the request type it was converted to |

## Breaking Change 9: Replicate Image Edits Removed from Generations Endpoint

The /v1/images/generations endpoint on the Replicate provider no longer accepts image editing parameters (source image, mask). It now only handles text-to-image generation.

If you were passing image editing parameters to /v1/images/generations on Replicate, switch to /v1/images/edits.

> [!NOTE]
>
> Support for image editing via /v1/images/edits on Replicate is also being removed in a follow-up release. Plan to migrate to an alternative provider.

## Breaking Change 10: Provider deployments removed - migrate to aliases

Provider deployment mappings should now live in the top-level aliases field on each key. Aliases work across all providers and map any model name to a provider-specific identifier (deployment name, inference profile ARN, fine-tuned model ID, etc.).

The database migration runs automatically on startup, migrating existing deployment data into aliases. Only config.json files need to be updated manually.
