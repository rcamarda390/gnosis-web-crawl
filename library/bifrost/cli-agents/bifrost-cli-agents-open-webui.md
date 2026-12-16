---
title: "Open WebUI"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/open-webui.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Open WebUI."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-open-webui-2.md
---

# Open WebUI

> Source: https://docs.getbifrost.ai/cli-agents/open-webui.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Open WebUI.

> Integrate Open WebUI with Bifrost to access any AI provider through a modern open-source chat interface with virtual keys and observability.

[Open WebUI](https://github.com/open-webui/open-webui) is a modern, open-source chat interface that supports OpenAI-compatible APIs. By adding Bifrost as a connection, you get access to any model configured in Bifrost through a familiar ChatGPT-like interface, plus governance features like virtual keys and built-in observability.

> [!NOTE]
>
> If your Allowed Headers are already set to *, you can skip this note. If not and you face issues integrating Bifrost with Open WebUI, try switching to * or adding the specific headers required by your client. By default, Bifrost whitelists: Content-Type, Authorization, X-Requested-With, X-Stainless-Timeout, and X-Api-Key.

## Setup

### 1. Install Open WebUI

Follow the [Open WebUI documentation](https://docs.openwebui.com/getting-started/installation/) for installation. Open WebUI can run via Docker, Docker Compose, or Kubernetes.

### 2. Add Bifrost as a Connection

> [!TIP]
>
> If running Open WebUI in Docker and Bifrost is on the host machine, use http://host.docker.internal:8080/v1 instead of localhost.

1. Open Open WebUI in your browser
2. Go to ⚙️ Admin Settings → Connections → OpenAI
3. Click ➕ Add Connection
4. Configure the following:

| Field | Value |
| - | - |
| URL | http://localhost:8080/v1 (or your Bifrost host, e.g. https://bifrost.yourcompany.com/v1) |
| API Key | Replace the example value with your actual Bifrost virtual key. Leave it empty only when your deployment does not require authentication. |

5. Click Save

Adding Bifrost as a connection in Open WebUI Admin Settings

### 3. Model Discovery

Open WebUI fetches available models from Bifrost's /v1/models endpoint. If auto-detection fails or you want to filter which models appear, add model IDs to the Model IDs (Filter) allowlist in the connection settings. Use Bifrost model IDs in provider/model format (e.g. openai/gpt-5, anthropic/claude-sonnet-4-5-20250929).

Bifrost models listed in the Open WebUI model selector

### 4. Start Chatting

Select your Bifrost connection's model from the chat model selector and start chatting.

Image generation and chat in Open WebUI powered by Bifrost

## Virtual Keys

When Bifrost has [virtual key authentication](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) enabled, set API Key in the connection to your virtual key. This lets you enforce usage limits, budgets, and access control per user or team.

For team deployments, create separate Open WebUI connections (or use different API keys per connection) - each virtual key can have its own rate limits, budgets, and provider access rules configured in the Bifrost dashboard.
