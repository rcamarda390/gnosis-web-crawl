---
title: "Passthrough: Anthropic Passthrough"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/passthrough.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Passthrough: Anthropic Passthrough."
relates_to: ["bifrost-integrations-passthrough", "bifrost-integrations-passthrough-3"]
---

# Passthrough

> Source: https://docs.getbifrost.ai/integrations/passthrough.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Passthrough: Anthropic Passthrough.

## Anthropic Passthrough

<Tabs group="anthropic-passthrough">
  <Tab title="Python SDK">
    ```python theme={null}
    import anthropic

    client = anthropic.Anthropic(
        base_url="http://localhost:8080/anthropic_passthrough",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>"  # Replace with your actual Bifrost virtual key.
    )

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[{"role": "user", "content": "hello from passthrough"}]
    )

    print(response.content[0].text)
    ```
  </Tab>

  <Tab title="cURL">
    ```bash theme={null}
    curl -X POST "http://localhost:8080/anthropic_passthrough/v1/messages" \
      -H "content-type: application/json" \
      -H "x-api-key: <YOUR-BIFROST-VIRTUAL-KEY>" \
      -H "anthropic-version: 2023-06-01" \
      -d '{
        "model": "claude-sonnet-4-20250514",
        "max_tokens": 1024,
        "messages": [{"role":"user","content":"hello from passthrough"}]
      }'
    ```
  </Tab>
</Tabs>

## Azure Passthrough

<Tabs group="azure-passthrough">
  <Tab title="Azure OpenAI SDK">
    ```python theme={null}
    from openai import AzureOpenAI

    client = AzureOpenAI(
        azure_endpoint="http://localhost:8080/azure_passthrough",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        api_version="2024-10-21",  # passed through as-is in the query string
    )

    response = client.chat.completions.create(
        model="gpt-4o",  # your Azure deployment name
        messages=[{"role": "user", "content": "hello from azure passthrough"}]
    )

    print(response.choices[0].message.content)
    ```
  </Tab>

  <Tab title="OpenAI SDK">
    ```python theme={null}
    from openai import OpenAI

    client = OpenAI(
        base_url="http://localhost:8080/azure_passthrough/openai/v1/",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
    )

    response = client.responses.create(
        model="gpt-4.1",  # your Azure deployment name
        input="hello from azure passthrough",
    )

    print(response.output_text)
    ```
  </Tab>

  <Tab title="Anthropic SDK (Anthropic on Azure)">
    ```python theme={null}
    import anthropic

    client = anthropic.Anthropic(
        base_url="http://localhost:8080/azure_passthrough",
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
    )

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[{"role": "user", "content": "hello from azure passthrough"}]
    )

    print(response.content[0].text)
    ```
  </Tab>

## Azure Passthrough (cont. 1)

  <Tab title="cURL">
    ```bash theme={null}
    curl -X POST "http://localhost:8080/azure_passthrough/openai/deployments/gpt-4o/chat/completions?api-version=2025-04-01-preview" \
      -H "content-type: application/json" \
      -H "api-key: <YOUR-BIFROST-VIRTUAL-KEY>" \
      -d '{
        "messages": [{"role": "user", "content": "hello from azure passthrough"}]
      }'
    ```
  </Tab>
</Tabs>

## GenAI Passthrough (Gemini)

<Tabs group="genai-passthrough">
  <Tab title="Python SDK">
    ```python theme={null}
    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(
        api_key="<YOUR-BIFROST-VIRTUAL-KEY>",  # Replace with your actual Bifrost virtual key.
        http_options=HttpOptions(base_url="http://localhost:8080/genai_passthrough")
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="hello from passthrough"
    )

    print(response.text)
    ```
  </Tab>

  <Tab title="cURL">
    ```bash theme={null}
    curl -X POST "http://localhost:8080/genai_passthrough/v1beta/models/gemini-2.5-flash:generateContent" \
      -H "content-type: application/json" \
      -H "x-goog-api-key: <YOUR-BIFROST-VIRTUAL-KEY>" \
      -d '{
        "contents":[{"parts":[{"text":"hello from passthrough"}]}]
      }'
    ```
  </Tab>
</Tabs>
