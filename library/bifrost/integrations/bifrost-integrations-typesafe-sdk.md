---
title: "TypeSafe SDK"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/typesafe-sdk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use TypeSafe SDK."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-typesafe-sdk-2.md
---

# TypeSafe SDK

> Source: https://docs.getbifrost.ai/integrations/typesafe-sdk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use TypeSafe SDK.

> Use TypeSafe's official Python and JavaScript SDKs with Bifrost by changing one base URL.

Bifrost exposes TypeSafe's native API 1:1 under the /typesafe prefix, so the official TypeSafe SDKs work by pointing their base URL at Bifrost. You keep the SDK's question builders, retries, and types - and gain Bifrost's key management, governance, logging, and cost tracking.

## Endpoints

| Native TypeSafe | Via Bifrost |
| - | - |
| POST https://api.typesafe.ai/v1/systemone | POST http://localhost:8080/typesafe/v1/systemone |
| Model listing (not offered upstream) | GET http://localhost:8080/typesafe/v1/models |

## Python SDK

Both SDKs read TYPESAFE_BASE_URL from the environment, so the zero-code-change setup is:

```bash theme={null}
export TYPESAFE_BASE_URL="http://localhost:8080/typesafe"
```

Or pass it explicitly (typesafe-sdk package):

```python theme={null}
from typesafe_sdk import TypeSafeClient, Noul

with TypeSafeClient(base_url="http://localhost:8080/typesafe") as client:
    response = client.system_one(
        state={"document": "I was charged twice. Please fix this ASAP."},
        questions={"billing": Noul(instructions="Is this ticket about billing?")},
    )
    print(response.nouls["billing"].noul)
```

## JavaScript / TypeScript SDK

@typesafe-ai/sdk takes baseURL (falls back to TYPESAFE_BASE_URL):

```ts theme={null}
import { TypeSafeClient, choice } from "@typesafe-ai/sdk";

const client = new TypeSafeClient({ baseURL: "http://localhost:8080/typesafe" });

const response = await client.systemOne({
  state: { document: "I was charged twice. Please fix this ASAP." },
  questions: {
    category: choice("What is this ticket about?", {
      billing: null,
      technical: null,
      other: null,
    }),
  },
});
```

## Authentication

The SDK's Authorization: Bearer header authenticates the request to Bifrost when Bifrost authentication is enabled. Configure the TypeSafe provider with its upstream keys - Bifrost selects and injects the provider key on the upstream call, so clients can use Bifrost virtual keys instead of raw TypeSafe keys.

Using a virtual key - pass it as the SDK's API key; governance (budgets, rate limits, model restrictions) applies per key:

```python theme={null}
from typesafe_sdk import TypeSafeClient, Noul

with TypeSafeClient(
    base_url="http://localhost:8080/typesafe",
    api_key="sk-bf-v1-your-virtual-key",  # Bifrost virtual key, not a TypeSafe key
) as client:
    response = client.system_one(
        state={"document": "I was charged twice."},
        questions={"billing": Noul(instructions="Is this ticket about billing?")},
    )
```

```ts theme={null}
import { TypeSafeClient } from "@typesafe-ai/sdk";

const client = new TypeSafeClient({
  baseURL: "http://localhost:8080/typesafe",
  apiKey: "sk-bf-v1-your-virtual-key", // Bifrost virtual key
});
```
