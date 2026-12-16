---
title: "LibreChat"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/librechat.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use LibreChat."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-librechat-2.md
---

# LibreChat

> Source: https://docs.getbifrost.ai/cli-agents/librechat.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use LibreChat.

> Integrate LibreChat with Bifrost to access any AI provider through a modern open-source chat interface with virtual keys and observability.

[LibreChat](https://github.com/danny-avila/LibreChat) is a modern, open-source chat client that supports multiple AI providers. By adding Bifrost as a custom provider, you get access to any model configured in Bifrost through a familiar chat interface, plus governance features like virtual keys and built-in observability.

> [!NOTE]
>
> If your Allowed Headers are already set to *, you can skip this note. If not and you face issues integrating Bifrost with LibreChat, try switching to * or adding the specific headers required by your client. By default, Bifrost whitelists: Content-Type, Authorization, X-Requested-With, X-Stainless-Timeout, and X-Api-Key.

## 1. Install LibreChat

Follow the [LibreChat documentation](https://www.librechat.ai/docs/local) for local setup. There are multiple installation options (Docker, npm, etc.).

## 2. Add Bifrost as a Custom Provider

Add the following to your librechat.yaml file:

```yaml theme={null}
custom:
  - name: "Bifrost"
    apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>" # Replace with your actual Bifrost virtual key.
    baseURL: "http://localhost:8080/v1"
    models:
      default: ["openai/gpt-4o"]
      fetch: true
    titleConvo: true
    titleModel: "openai/gpt-4o"
    summarize: false
    summaryModel: "openai/gpt-4o"
    forcePrompt: false
    modelDisplayLabel: "Bifrost"
    iconURL: https://getbifrost.ai/bifrost-logo.png
```

| Field | Description |
| - | - |
| apiKey | Replace the example value with your actual Bifrost virtual key. Omit it only when your deployment does not require authentication. |
| baseURL | Bifrost gateway URL + /v1 (LibreChat uses OpenAI format) |
| models.default | Default models to show. Use Bifrost model IDs (provider/model) |
| models.fetch | Set true to fetch available models from Bifrost |
| titleConvo | Use AI for conversation title generation |
| titleModel | Model for title generation |
| summarize | Enable chat summary generation |
| summaryModel | Model for summaries |

> [!TIP]
>
> Set models.fetch: true to automatically discover all models configured in Bifrost. This keeps your LibreChat model list in sync with your Bifrost provider configuration.

> [!NOTE]
>
> If you're running LibreChat in Docker, it does not automatically use librechat.yaml. See [Step 1 of the LibreChat custom endpoints guide](https://www.librechat.ai/docs/quick_start/custom_endpoints#step-1-create-or-edit-a-docker-override-file) for how to mount or override the config.

## 3. Docker Networking

Choose the correct baseURL for your setup:

| Setup | baseURL |
| - | - |
| LibreChat and Bifrost on same host | http://localhost:8080/v1 |
| LibreChat in Docker Desktop, Bifrost on host | http://host.docker.internal:8080/v1 |
| LibreChat in Docker Engine (Linux), Bifrost on host | Add --add-host=host.docker.internal:host-gateway to docker run, or extra_hosts: ["host.docker.internal:host-gateway"] in Compose, then use http://host.docker.internal:8080/v1 |
| Both in same Docker network | http://bifrost-container-name:8080/v1 |

## 4. Run LibreChat

Start LibreChat. Bifrost will appear as a provider with all configured models available.

## Virtual Keys

When Bifrost has [virtual key authentication](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) enabled, set apiKey to your virtual key:

```yaml theme={null}
apiKey: "<YOUR-BIFROST-VIRTUAL-KEY>"
```

This lets you enforce usage limits, budgets, and access control per user or team. For team deployments, create a separate virtual key for each team or environment - each key can have its own rate limits, budgets, and provider access rules configured in the Bifrost dashboard.
