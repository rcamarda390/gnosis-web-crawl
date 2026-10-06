---
title: "Opencode"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/opencode.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Opencode."
relates_to: ["bifrost-cli-agents-opencode-2"]
---

# Opencode

> Source: https://docs.getbifrost.ai/cli-agents/opencode.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Opencode.

> Use Opencode with Bifrost to access any AI provider through a terminal-based coding assistant with virtual keys and observability.

[Opencode](https://github.com/sst/opencode) is an AI-powered coding application that supports OpenAI-compatible APIs. By pointing it at Bifrost, you get access to any provider/model in your Bifrost configuration, plus governance features like virtual keys, built-in observability, and per-model options for reasoning effort, thinking budget, and more.

<img src="https://mintcdn.com/bifrost/GKKX5IubjuB02wGm/media/opencode-with-bifrost.png?fit=max&auto=format&n=GKKX5IubjuB02wGm&q=85&s=d62cf7c684a529dcd649bf2a6522e90a" alt="Opencode with Bifrost" width="1418" height="1037" data-path="media/opencode-with-bifrost.png" />

<Note>
  If your Allowed Headers are already set to `*`, you can skip this note. If not and you face issues integrating Bifrost with OpenCode, try switching to `*` or adding the specific headers required by your client. By default, Bifrost whitelists: `Content-Type`, `Authorization`, `X-Requested-With`, `X-Stainless-Timeout`, and `X-Api-Key`.
</Note>

## Setup

<Tip>
  OpenCode sends `x-session-affinity` and `x-session-id` on every request, so a session sticks to the provider and key that served it and keeps hitting the same prompt cache, with nothing to configure. See [Session Affinity](/providers/session-affinity).
</Tip>

### 1. Configure OpenCode to work with Bifrost

OpenCode uses a JSON config file (`opencode.json`) to configure providers. Point your provider's `baseURL` to Bifrost.

### Using OpenAI-compatible endpoint

Route OpenAI and other providers through Bifrost's OpenAI endpoint:

```jsonc theme={null}
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "openai": {
      "name": "Bifrost",
      "options": {
        "baseURL": "http://localhost:8080/openai",
        "apiKey": "your-bifrost-key"
      },
      "models": {
        "openai/gpt-5": {},
        "anthropic/claude-sonnet-4-5-20250929": {},
        "gemini/gemini-2.5-pro": {}
      }
    }
  },
  "model": "openai/gpt-5"
}
```

### Using Anthropic endpoint

Route Anthropic models through Bifrost's Anthropic endpoint:

```jsonc theme={null}
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "anthropic": {
      "name": "Bifrost",
      "options": {
        "baseURL": "http://localhost:8080/anthropic/v1",
        "apiKey": "your-bifrost-key"
      },
      "models": {
        "anthropic/claude-sonnet-4-5-20250929": {}
      }
    }
  },
  "model": "anthropic/claude-sonnet-4-5-20250929"
}
```

<Tip>
  You can also use the `/connect` command in the OpenCode TUI to configure credentials interactively, then update the `baseURL` in your config file.
</Tip>

## Virtual Keys

When Bifrost has [virtual key authentication](/features/governance/virtual-keys) enabled, set `apiKey` in your provider options to your virtual key:

```jsonc theme={null}
"options": {
  "baseURL": "http://localhost:8080/openai",
  "apiKey": "bf-your-virtual-key-here"
}
```

This lets you enforce usage limits, budgets, and access control per user or environment. For team deployments, create a separate virtual key for each team - each key can have its own rate limits, budgets, and provider access rules configured in the Bifrost dashboard.

## Model Selection

Set your default models in `opencode.json`:

```jsonc theme={null}
{
  "model": "openai/gpt-5",
  "small_model": "anthropic/claude-haiku-4-5"
}
```

Switch models in the TUI with <key>ctrl</key>+<key>p</key>

<img src="https://mintcdn.com/bifrost/GKKX5IubjuB02wGm/media/opencode-model-selection.png?fit=max&auto=format&n=GKKX5IubjuB02wGm&q=85&s=52bf9596d02da6848a4613f581efdac8" alt="Opencode model selection" width="1418" height="1037" data-path="media/opencode-model-selection.png" />

* Use powerful models like `openai/gpt-5` or `anthropic/claude-sonnet-4-5-20250929` for complex coding tasks
* Use fast models like `groq/llama-3.3-70b-versatile` for quick completions
* Set `small_model` to a lighter model for faster, lower-cost operations
