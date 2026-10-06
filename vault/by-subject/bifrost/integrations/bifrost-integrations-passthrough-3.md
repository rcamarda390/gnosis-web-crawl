---
title: "Passthrough: GenAI Passthrough (Vertex-style request)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/passthrough.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Passthrough: GenAI Passthrough (Vertex-style request)."
relates_to: ["bifrost-integrations-passthrough", "bifrost-integrations-passthrough-2"]
---

# Passthrough

> Source: https://docs.getbifrost.ai/integrations/passthrough.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Passthrough: GenAI Passthrough (Vertex-style request).

## GenAI Passthrough (Vertex-style request)

<Tabs group="vertex-passthrough">
  <Tab title="Python SDK">
    ```python theme={null}
    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(
        vertexai=True,
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        http_options=HttpOptions(base_url="http://localhost:8080/genai_passthrough")
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="hello from vertex passthrough"
    )

    print(response.text)
    ```
  </Tab>

  <Tab title="cURL">
    ```bash theme={null}
    curl -X POST "http://localhost:8080/genai_passthrough/v1/projects/my-project/locations/us-central1/publishers/google/models/gemini-2.5-flash:generateContent" \
      -H "content-type: application/json" \
      -H "authorization: Bearer <YOUR-BIFROST-VIRTUAL-KEY>" \
      -d '{
        "contents":[{"parts":[{"text":"hello from vertex passthrough"}]}]
      }'
    ```
  </Tab>
</Tabs>

***

## Notes

* Use passthrough when you need a provider endpoint that is not directly supported by Bifrost integration routes yet.
* **Provider key selection is done by Bifrost, not by the caller.** On every passthrough endpoint, the client's `authorization`, `api-key`, `x-api-key`, and `x-goog-api-key` headers are dropped before the request leaves Bifrost, and the upstream auth header (including Azure's `api-key` / OAuth token) is set from the Bifrost key config.
* The only exception is [direct API keys](../providers/request-options#direct-api-key), which need both the server-side `allow_direct_keys` setting and a per-request `x-bf-direct-key: true` header. Without both, a raw provider key in the request is ignored.
* For Azure `/openai/deployments/` routes, Bifrost injects `api-version=2025-04-01-preview` when the caller does not supply one. Supply your own `api-version` query parameter to use a different version (e.g. `2024-10-21` for the latest GA, or a newer preview).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
