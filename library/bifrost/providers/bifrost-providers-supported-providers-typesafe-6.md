---
title: "TypeSafe: Native Integration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use TypeSafe: Native Integration."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe-5.md
---

# TypeSafe

> Source: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use TypeSafe: Native Integration.

## Native Integration

Bifrost also exposes TypeSafe's native API 1:1 under the /typesafe prefix, for clients written against TypeSafe directly:

| Native Endpoint | Method | Notes |
| - | - | - |
| /typesafe/v1/systemone | POST | Native request/response shape: a state and questions keyed by name, with assets as JSON or multipart |
| /typesafe/v1/models | GET | Native {"models": [{"name", "description", "release_date"}]} shape from the endpoint's own listing |

The native route accepts bare model IDs (jev-1.13.0) exactly as TypeSafe does, and additionally accepts typesafe/-prefixed IDs.

> [!NOTE]
>
> Success and error responses from the TypeSafe provider are relayed byte-for-byte (answer and usage metadata outside the shared shape, and native detail values, all survive), together with upstream headers such as x-typesafe-request-id and Retry-After. Cached and fallback responses are rebuilt in the native shape. Additional top-level request fields the SDK forwards (for example a compatible endpoint's images) reach the endpoint unchanged; a fallback to an LLM refuses such a request with 400 instead of answering it text-only. Requests rejected by Bifrost's local validation use the {"detail": {"error_type", "message"}} envelope with 400.

## Model Naming

| Model | Notes |
| - | - |
| jev-1.13.0 | Versioned release; reads images |
| jev-1.14.0 | Versioned release; reads images and answers box questions |
| jev-latest | Alias for the latest release |
| jev-preview | Alias for the preview release |

Aliases resolve upstream, and responses always report the resolved versioned model. TypeSafe bills input tokens only; the jev pricing, 64k context window, and rate limits are documented at [docs.typesafe.ai/models](https://docs.typesafe.ai/models).
