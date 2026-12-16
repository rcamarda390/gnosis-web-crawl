---
title: "GitHub Copilot: GitHub Copilot CLI"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/github-copilot.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use GitHub Copilot: GitHub Copilot CLI."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-github-copilot.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-github-copilot-3.md
---

# GitHub Copilot

> Source: https://docs.getbifrost.ai/cli-agents/github-copilot.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitHub Copilot: GitHub Copilot CLI.

## GitHub Copilot CLI

[Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli) is GitHub's agentic terminal coding agent - it inspects your repo, edits files, runs commands, and reviews diffs from the shell.

### Installing Copilot CLI

```bash theme={null}
npm install -g @github/copilot
```

Requires Node.js 22 or later. WinGet, Homebrew, and standalone binary installs are also available - see the [installation docs](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli).

### Configuring Copilot CLI with Bifrost

Copilot CLI reads its model provider from environment variables, set before launching:

```bash theme={null}
export COPILOT_PROVIDER_TYPE=openai
export COPILOT_PROVIDER_BASE_URL=http://localhost:8080/openai/v1
export COPILOT_PROVIDER_API_KEY=<bifrost_virtual_key>
export COPILOT_MODEL=openai/gpt-5
```

```bash theme={null}
copilot
```

Always launch copilot from the same terminal session where you exported these variables, or add them to your shell profile - GUI-launched terminals and IDE-integrated shells won't pick up an interactive export unless the environment is configured there too.

You can also switch models per run with the --model flag:

```bash theme={null}
copilot --model anthropic/claude-sonnet-4-5-20250929
```

> [!NOTE]
>
> Set COPILOT_PROVIDER_TYPE=anthropic and COPILOT_PROVIDER_BASE_URL=http://localhost:8080/anthropic to route Copilot CLI through Bifrost's native Anthropic-compatible surface instead.

> [!WARNING]
>
> Models used with Copilot CLI must support tool calling and streaming - Copilot CLI relies on both for file edits, command execution, and multi-step tasks. GitHub recommends a minimum 128k context window.

## GitHub Copilot Chat (VS Code Extension)

The Copilot Chat extension's current BYOK path is the Custom Endpoint model provider (the older github.copilot.chat.customOAIModels setting still works but is deprecated).

1. Open the Command Palette and run Chat: Manage Language Models (or click the gear icon in the chat model picker).
2. Choose Add Models → Custom Endpoint. VS Code creates/opens a chatLanguageModels.json file.
3. Add an entry pointing at Bifrost:

```json theme={null}
[
  {
    "name": "Bifrost",
    "vendor": "customendpoint",
    "apiKey": "${input:bifrostApiKey}",
    "apiType": "chat-completions",
    "models": [
      {
        "id": "anthropic/claude-sonnet-4-5-20250929",
        "name": "Claude Sonnet 4.5 (Bifrost)",
        "url": "http://localhost:8080/openai/v1/chat/completions",
        "toolCalling": true,
        "vision": true,
        "maxInputTokens": 200000,
        "maxOutputTokens": 8192
      },
      {
        "id": "openai/gpt-5",
        "name": "GPT-5 (Bifrost)",
        "url": "http://localhost:8080/openai/v1/chat/completions",
        "toolCalling": true,
        "vision": true,
        "maxInputTokens": 400000,
        "maxOutputTokens": 128000
      }
    ]
  }
]
```

4. Save the file. VS Code will prompt you to enter the API key securely on first use - enter your Bifrost virtual key; it's stored in VS Code's secret storage, not in chatLanguageModels.json.
5. Open the chat model picker and select one of your Bifrost models.

Add one models entry per Bifrost model you want selectable, using the provider/model-name format for id.

> [!NOTE]
>
> apiType also accepts "messages" (Anthropic's Messages API) and "responses" (OpenAI's Responses API). To use Bifrost's native Anthropic surface instead, set "apiType": "messages" and point url at http://localhost:8080/anthropic/v1/messages.

## Using Virtual Keys

Bifrost [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) work as the API key in all three surfaces - the Copilot app's provider API key, Copilot CLI's COPILOT_PROVIDER_API_KEY, and the VS Code extension's Custom Endpoint API key. Virtual keys let you enforce budgets, rate limits, and provider access controls per user or team without sharing raw provider credentials.
