---
title: "Zed Editor"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/zed-editor.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Zed Editor."
relates_to: ["bifrost-cli-agents-zed-editor-2"]
---

# Zed Editor

> Source: https://docs.getbifrost.ai/cli-agents/zed-editor.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Zed Editor.

> Integrate Zed editor with Bifrost to use any AI provider for code assistance with virtual keys and observability.

[Zed](https://zed.dev/) is a high-performance editor with built-in AI assistant support. It can connect to any OpenAI-compatible API, making Bifrost a natural fit for universal model access across providers, plus governance features like virtual keys and built-in observability.

<img src="https://mintcdn.com/bifrost/Ek4Oe-i0ktmPAu4d/media/zed-editor-integration.png?fit=max&auto=format&n=Ek4Oe-i0ktmPAu4d&q=85&s=3c18e3fee951a3190c7d40775fe6b317" alt="Zed editor integration" width="3332" height="2454" data-path="media/zed-editor-integration.png" />

<Note>
  If your Allowed Headers are already set to `*`, you can skip this note. If not and you face issues integrating Bifrost with Zed, try switching to `*` or adding the specific headers required by your client. By default, Bifrost whitelists: `Content-Type`, `Authorization`, `X-Requested-With`, `X-Stainless-Timeout`, and `X-Api-Key`.
</Note>

## Setup

### 1. Configure Bifrost Provider

Add Bifrost to Zed's `language_models.openai_compatible` configuration. This is typically in your Zed settings (JSON) or workspace config.

```json theme={null}
"language_models": {
  "openai_compatible": {
    "Bifrost": {
      "api_url": "http://localhost:8080/openai",
      "available_models": [
        {
          "name": "anthropic/claude-sonnet-4.5",
          "max_tokens": 200000,
          "max_output_tokens": 4096,
          "capabilities": {
            "tools": true,
            "images": true,
            "parallel_tool_calls": true,
            "prompt_cache_key": false
          }
        },
        {
          "name": "openai/gpt-4o",
          "max_tokens": 128000,
          "max_output_tokens": 4096,
          "capabilities": {
            "tools": true,
            "images": true,
            "parallel_tool_calls": true,
            "prompt_cache_key": false
          }
        },
        {
          "name": "openai/gpt-5",
          "max_tokens": 256000,
          "max_output_tokens": 4096,
          "capabilities": {
            "tools": true,
            "images": true,
            "parallel_tool_calls": true,
            "prompt_cache_key": false
          }
        }
      ]
    }
  }
}
```

Replace `http://localhost:8080/openai` with your Bifrost gateway URL + `/openai`.

### 2. Model Capabilities

| Field | Description |
| - | - |
| `tools` | Enable tool/function calling |
| `images` | Enable image input (vision) |
| `parallel_tool_calls` | Support multiple tool calls in one response |
| `prompt_cache_key` | Enable prompt caching (set `false` if not supported) |

Use Bifrost model IDs in `provider/model` format (e.g. `openai/gpt-5`, `anthropic/claude-sonnet-4.5`). Ensure these models are configured in Bifrost.

### 3. Reload Workspace

After changing the configuration, reload the workspace so Zed recognizes and reloads the provider list.

## Virtual Keys

When Bifrost has [virtual key authentication](/features/governance/virtual-keys) enabled, add an `api_key` field to the Bifrost provider config (check Zed's documentation for the exact field name - it may vary by version):

```json theme={null}
"Bifrost": {
  "api_url": "http://localhost:8080/openai",
  "api_key": "bf-your-virtual-key-here",
  "available_models": [...]
}
```

This lets you enforce usage limits, budgets, and access control per user or team. For team deployments, create a separate virtual key for each team or environment - each key can have its own rate limits, budgets, and provider access rules configured in the Bifrost dashboard.

## Model Selection

Zed lets you assign models to different AI features. Use Bifrost model IDs in `provider/model` format to access any configured provider:

* Use powerful models like `openai/gpt-5` or `anthropic/claude-sonnet-4-5-20250929` for complex code generation and refactoring
* Use fast models like `groq/llama-3.3-70b-versatile` for quick completions and inline suggestions
