---
title: "TypeSafe: Native Integration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use TypeSafe: Native Integration."
relates_to: ["bifrost-providers-supported-providers-typesafe", "bifrost-providers-supported-providers-typesafe-2"]
---

# TypeSafe

> Source: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use TypeSafe: Native Integration.

## Native Integration

Bifrost also exposes TypeSafe's native API 1:1 under the `/typesafe` prefix, for clients written against TypeSafe directly:

| Native Endpoint | Method | Notes |
| - | - | - |
| `/typesafe/v1/systemone` | POST | Native request/response shape; questions use `type` instead of `kind` |
| `/typesafe/v1/models` | GET | Native `{"models": [{"name", "description", "release_date"}]}` shape, served from the datasheet |

The native route accepts bare model IDs (`jev-1.13.0`) exactly as TypeSafe does, and additionally accepts `typesafe/`-prefixed IDs.

<Note>
  Success responses are shape-compatible with TypeSafe's own API - identical byte-for-byte only on the raw-response passthrough path, otherwise rebuilt and re-encoded (native shape preserved, exact JSON byte ordering not guaranteed). Error responses use TypeSafe's native `{"detail": {"error_type", "message"}}` shape with upstream status codes preserved. Requests rejected by Bifrost's local validation return `400` where TypeSafe's own validation would return `422`.
</Note>

## Model Naming

| Model | Notes |
| - | - |
| `jev-1.13.0` | Current versioned release |
| `jev-latest` | Alias, currently resolves to `jev-1.13.0` |
| `jev-preview` | Preview alias, currently resolves to `jev-1.13.0` |

Responses always report the resolved versioned model. TypeSafe bills input tokens only; the jev pricing, 64k context window, and rate limits are documented at [docs.typesafe.ai/models](https://docs.typesafe.ai/models).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
