---
title: "Qwen Code"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/qwen-code.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Qwen Code."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-qwen-code-2.md
---

# Qwen Code

> Source: https://docs.getbifrost.ai/cli-agents/qwen-code.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Qwen Code.

> Use Alibaba's Qwen Code with Bifrost for AI-powered coding with any provider, virtual keys, and observability.

[Qwen Code](https://github.com/QwenLM/qwen-code) is Alibaba's powerful coding assistant with advanced reasoning capabilities. By connecting it to Bifrost, you get access to any provider/model in your Bifrost configuration, plus governance features like virtual keys and built-in observability.

> [!NOTE]
>
> If your Allowed Headers are already set to *, you can skip this note. If not and you face issues integrating Bifrost with Qwen Code, try switching to * or adding the specific headers required by your client. By default, Bifrost whitelists: Content-Type, Authorization, X-Requested-With, X-Stainless-Timeout, and X-Api-Key.

## Setup

### 1. Install Qwen Code

```bash theme={null}
npm install -g @qwen-code/qwen-code
```

### 2. Configure Bifrost as a Model Provider

Qwen Code uses ~/.qwen/settings.json to configure model providers. Add Bifrost as an OpenAI-compatible provider:

```json theme={null}
{
  "modelProviders": {
    "openai": [
      {
        "id": "openai/gpt-5",
        "name": "GPT-5 (via Bifrost)",
        "baseUrl": "http://localhost:8080/openai",
        "envKey": "OPENAI_API_KEY"
      },
      {
        "id": "anthropic/claude-sonnet-4-5-20250929",
        "name": "Claude Sonnet 4.5 (via Bifrost)",
        "baseUrl": "http://localhost:8080/openai",
        "envKey": "OPENAI_API_KEY"
      }
    ]
  },
  "security": {
    "auth": {
      "selectedType": "openai"
    }
  },
  "model": {
    "name": "openai/gpt-5"
  }
}
```

### 3. Set Your API Key

Set the OPENAI_API_KEY environment variable to your Bifrost virtual key or provider API key:

```bash theme={null}
export OPENAI_API_KEY=your-bifrost-virtual-key
```

Alternatively, use a .env file in ~/.qwen/.env:

```
OPENAI_API_KEY=your-bifrost-virtual-key
```

### 4. Run Qwen Code

```bash theme={null}
qwen
```

> [!TIP]
>
> You can also use environment variables for a minimal setup. Set OPENAI_BASE_URL and OPENAI_API_KEY, then run qwen. Note: some Qwen Code versions prioritize settings.json over env vars - use settings.json for reliable configuration.

## Virtual Keys

When Bifrost has [virtual key authentication](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) enabled, set OPENAI_API_KEY to your virtual key. This lets you enforce usage limits, budgets, and access control per user or environment.

For team deployments, create a separate virtual key for each team - each key can have its own rate limits, budgets, and provider access rules configured in the Bifrost dashboard.

## Model Selection

Use the /model command to switch between models at runtime. All models configured in your modelProviders appear in the picker.

```bash theme={null}
# Launch with a specific model
qwen --model "anthropic/claude-sonnet-4-5-20250929"
```

* Use powerful models like openai/gpt-5 or anthropic/claude-sonnet-4-5-20250929 for complex coding tasks
* Use fast models like groq/llama-3.3-70b-versatile for quick completions
