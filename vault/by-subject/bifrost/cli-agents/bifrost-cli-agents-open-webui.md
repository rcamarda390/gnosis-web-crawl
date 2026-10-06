---
title: "Open WebUI"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/open-webui.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Open WebUI."
relates_to: ["bifrost-cli-agents-open-webui-2"]
---

# Open WebUI

> Source: https://docs.getbifrost.ai/cli-agents/open-webui.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Open WebUI.

> Integrate Open WebUI with Bifrost to access any AI provider through a modern open-source chat interface with virtual keys and observability.

[Open WebUI](https://github.com/open-webui/open-webui) is a modern, open-source chat interface that supports OpenAI-compatible APIs. By adding Bifrost as a connection, you get access to any model configured in Bifrost through a familiar ChatGPT-like interface, plus governance features like virtual keys and built-in observability.

<Note>
  If your Allowed Headers are already set to `*`, you can skip this note. If not and you face issues integrating Bifrost with Open WebUI, try switching to `*` or adding the specific headers required by your client. By default, Bifrost whitelists: `Content-Type`, `Authorization`, `X-Requested-With`, `X-Stainless-Timeout`, and `X-Api-Key`.
</Note>

## 1. Install Open WebUI

Follow the [Open WebUI documentation](https://docs.openwebui.com/getting-started/installation/) for installation. Open WebUI can run via Docker, Docker Compose, or Kubernetes.

## 2. Add Bifrost as a Connection

<Tip>
  If running Open WebUI in Docker and Bifrost is on the host machine, use `http://host.docker.internal:8080/v1` instead of `localhost`.
</Tip>

1. Open Open WebUI in your browser
2. Go to **⚙️ Admin Settings** → **Connections** → **OpenAI**
3. Click **➕ Add Connection**
4. Configure the following:

| Field | Value |
| - | - |
| **URL** | `http://localhost:8080/v1` (or your Bifrost host, e.g. `https://bifrost.yourcompany.com/v1`) |
| **API Key** | Replace the example value with your actual Bifrost virtual key. Leave it empty only when your deployment does not require authentication. |

5. Click **Save**

<img src="https://mintcdn.com/bifrost/GaDUBeia3NkG0qfx/media/owui-edit-connections.png?fit=max&auto=format&n=GaDUBeia3NkG0qfx&q=85&s=a9fdb42dff52e3d88618b931ae4fd9fe" alt="Adding Bifrost as a connection in Open WebUI Admin Settings" width="3528" height="2468" data-path="media/owui-edit-connections.png" />

## 3. Model Discovery

Open WebUI fetches available models from Bifrost's `/v1/models` endpoint. If auto-detection fails or you want to filter which models appear, add model IDs to the **Model IDs (Filter)** allowlist in the connection settings. Use Bifrost model IDs in `provider/model` format (e.g. `openai/gpt-5`, `anthropic/claude-sonnet-4-5-20250929`).

<img src="https://mintcdn.com/bifrost/GaDUBeia3NkG0qfx/media/owui-model-selector.png?fit=max&auto=format&n=GaDUBeia3NkG0qfx&q=85&s=860b0b97761d9e2c4605a8cc7b260583" alt="Bifrost models listed in the Open WebUI model selector" width="3528" height="2468" data-path="media/owui-model-selector.png" />

## 4. Start Chatting

Select your Bifrost connection's model from the chat model selector and start chatting.

<img src="https://mintcdn.com/bifrost/GaDUBeia3NkG0qfx/media/owui-image-1.png?fit=max&auto=format&n=GaDUBeia3NkG0qfx&q=85&s=91965a5ac132272fe652b8015c2c04e5" alt="Image generation and chat in Open WebUI powered by Bifrost" width="3528" height="2468" data-path="media/owui-image-1.png" />

## Virtual Keys

When Bifrost has [virtual key authentication](/features/governance/virtual-keys) enabled, set **API Key** in the connection to your virtual key. This lets you enforce usage limits, budgets, and access control per user or team.

For team deployments, create separate Open WebUI connections (or use different API keys per connection) - each virtual key can have its own rate limits, budgets, and provider access rules configured in the Bifrost dashboard.
