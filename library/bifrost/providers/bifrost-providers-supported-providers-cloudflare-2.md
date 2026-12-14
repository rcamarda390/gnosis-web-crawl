---
title: "Cloudflare: Migrating a custom cloudflare provider"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/cloudflare.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Cloudflare: Migrating a custom cloudflare provider."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cloudflare.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-cloudflare-3.md
---

# Cloudflare

> Source: https://docs.getbifrost.ai/providers/supported-providers/cloudflare.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Cloudflare: Migrating a custom cloudflare provider.

## Migrating a custom cloudflare provider

If you added Workers AI earlier as a custom provider named cloudflare, that name is now reserved: the custom provider can no longer be saved, and its config.json entry is skipped.

Open it in Model Providers and the UI offers to migrate it to the built-in provider, as long as its base URL is a Workers AI URL (https://api.cloudflare.com/client/v4/accounts/<ACCOUNT_ID>/ai, with or without /v1):

1. Review the preview. The account ID is read from the base URL, and the token from the Authorization header if the old provider was keyless. Fill in either by hand if it could not be read.
2. Re-enter any secret stored as a masked literal; env. references carry over.
3. Confirm. Keys, virtual key grants, budgets, and rate limits keep working. Request path overrides and allowed-request restrictions are not carried over.

If the migration fails partway, Bifrost tries to restore the old provider. Keys stored only as masked literals cannot be restored, and the dialog warns about this first.

A custom provider pointing anywhere else, such as AI Gateway, cannot be migrated. Recreate it under another name, such as cloudflare-custom.

## 1. Chat Completions

Cloudflare uses the OpenAI-compatible chat format. See [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md) for the parameter reference. Models use Cloudflare's full IDs:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "cloudflare/@cf/meta/llama-4-scout-17b-16e-instruct",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

Streaming uses the same endpoint with "stream": true.

## 2. Responses API

Responses requests are converted to Chat Completions and back, for both non-streaming and streaming calls:

```
BifrostResponsesRequest
  → ToChatRequest()
  → ChatCompletion
  → ToBifrostResponsesResponse()
```

## 3. Embeddings

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "cloudflare/@cf/baai/bge-large-en-v1.5",
    "input": "Bifrost is an AI gateway"
  }'
```

## 4. Decisions

Clef models answer [/v1/decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md):

| Model | Notes |
| - | - |
| clef | 65k-token context |
| clef-flash | Smaller and cheaper. Rejects inputs over 24,576 tokens with a 413 instead of truncating. Cold starts can take 4-6 seconds |
| clef-omni | |

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "cloudflare/clef-flash",
    "input": "Customer message: I was double charged and nobody replied to my two emails.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" }
    ]
  }'
```

You can also write the full Workers AI ID, cloudflare/@cf/cloudflare/clef-flash; it is the same model. Clef uses TypeSafe's System One format, so questions are converted as on [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md). Differences from TypeSafe:

* Images are supported. input_image parts are moved into Clef's images field. Send them as base64 data URLs.
* Validation is strict. Clef returns a 422 for a null input or for any field it does not define, so do not pass extra params to it.

A model Workers AI does not serve returns Cloudflare's own error. A [router](by-subject/bifrost/features/bifrost-features-routers.md) can use Clef as its classifier; pick Cloudflare and it starts on @cf/cloudflare/clef-flash.

## 5. List Models

The model list comes from each key's Workers AI account. It includes text generation and embedding models, plus the Clef models, under Cloudflare's IDs: for example cloudflare/@cf/meta/llama-4-scout-17b-16e-instruct and cloudflare/@cf/cloudflare/clef-flash. Models for operations Bifrost does not support yet (image, speech) are left out.

To list only the decision models, call GET /api/models?provider=cloudflare&decisions=true.
