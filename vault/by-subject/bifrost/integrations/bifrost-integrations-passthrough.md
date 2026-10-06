---
title: "Passthrough"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/passthrough.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Passthrough."
relates_to: ["bifrost-integrations-passthrough-2"]
---

# Passthrough

> Source: https://docs.getbifrost.ai/integrations/passthrough.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Passthrough.

> Forward provider-native requests through Bifrost with full core pipeline processing, including logs and observability.

## Overview

Passthrough integrations let you call provider-native API paths and payloads through Bifrost without route-level request/response conversion.

When you use passthrough endpoints, the request still flows through Bifrost core logic. You keep Bifrost features such as logging and observability while sending provider-native paths and bodies.

***

## Endpoints

* `/openai_passthrough`
  Default provider: `openai`
* `/anthropic_passthrough`
  Default provider: `anthropic`
* `/azure_passthrough`
  Default provider: `azure`
* `/genai_passthrough`
  Default provider: `gemini` (with automatic Vertex detection for clients configured to use Vertex)

***

## How It Works

1. Send your request to a passthrough endpoint (OpenAI, Anthropic, Azure, or GenAI passthrough).
2. The integration strips the passthrough prefix and forwards the remaining provider-native path/body.
3. **Bifrost picks the provider key.** Client-supplied provider credentials (`authorization`, `api-key`, `x-api-key`, `x-goog-api-key`) are stripped from the request, and Bifrost selects a key from its own key config for the resolved provider and model.
4. Bifrost handles provider execution through core inference and plugin pipelines.
5. Response status, headers, and body are returned as passthrough output (for both stream and non-stream requests).

<Warning>
  **Authenticate to Bifrost with your Bifrost virtual key, not your provider API key.** Passthrough is not a credential proxy — provider keys in the incoming request are never forwarded upstream. Bifrost always injects the key it selects from its configured keys.
</Warning>

<Note>
  Claude Code OAuth sign-in (`Authorization: Bearer sk-ant-oat…`) is handled separately on the regular `/anthropic` route, where Bifrost forwards the caller's token instead of selecting a key. Point Claude Code there — no passthrough endpoint needed. See [Claude Code authentication](../cli-agents/claude-code#anthropic_custom_headers-alternative).
</Note>

***

## Provider Selection Rules

### OpenAI Passthrough

* Uses `openai` as the default provider.

### Anthropic Passthrough

* Uses `anthropic` as the default provider.

### Azure Passthrough

* Uses `azure` as the default provider.
* Requires an Azure key with `endpoint` configured.
* **`api-version` handling varies by route:**
  * `/openai/deployments/` routes: if the caller omits `api-version`, Bifrost injects a default (`2025-04-01-preview`). Pass your own `api-version` to override — for example, to pin to a GA version or use a specific preview version.

### GenAI Passthrough

* Uses `gemini` by default.
* Automatically switches to `vertex` when Vertex patterns are detected, such as:
  * URL path containing `/projects/{PROJECT_ID}/locations/{LOCATION}/`
  * Request body `model` containing a Vertex resource path
  * OAuth token pattern typically used for Vertex (`Bearer ya29...`)

***

## OpenAI Passthrough

<Tabs group="openai-passthrough">
  <Tab title="Python SDK">
    ```python theme={null}
    import openai

    client = openai.OpenAI(
        base_url="http://localhost:8080/openai_passthrough/v1",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "hello from passthrough"}]
    )

    print(response.choices[0].message.content)
    ```
  </Tab>

  <Tab title="cURL">
    ```bash theme={null}
    curl -X POST "http://localhost:8080/openai_passthrough/v1/chat/completions" \
      -H "content-type: application/json" \
      -H "authorization: Bearer <YOUR-BIFROST-VIRTUAL-KEY>" \
      -d '{
        "model": "gpt-4o-mini",
        "messages": [{"role":"user","content":"hello from passthrough"}]
      }'
    ```
  </Tab>
</Tabs>
