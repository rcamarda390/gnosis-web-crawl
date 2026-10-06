---
title: "Claude Code: 2. Using provider-specific model pinning"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Claude Code: 2. Using provider-specific model pinning."
relates_to: ["bifrost-cli-agents-claude-code", "bifrost-cli-agents-claude-code-2", "bifrost-cli-agents-claude-code-4"]
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Claude Code: 2. Using provider-specific model pinning.

## 2. Using provider-specific model pinning

This approach pins Claude Code's Haiku/Sonnet slots to specific provider+model identifiers up front. Under the hood it behaves like Bifrost's [static aliasing](/providers/aliasing-models#static-aliasing) — the value you set is the exact target Bifrost forwards to. You can pin to **any model on any provider** Bifrost is configured for (Anthropic, Bedrock, Vertex, Azure, OpenAI, Gemini, etc.), not just Claude models on different clouds. The only requirement is that the model you pick supports the tool-calling features Claude Code needs for the operations you intend to use (file edits, bash, web search, computer use, etc.).

#### Anthropic

Update `settings.json` to pick Anthropic models. For Anthropic models, you don't need to prefix models with provider name.

```json theme={null}
"env": {
  "ANTHROPIC_BASE_URL": "http://localhost:8080/anthropic",
  "ANTHROPIC_AUTH_TOKEN": "your-virtual-key",
  "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-4-5",
  "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-4-6"
}
```

#### Bedrock

Update `settings.json` to pick Anthropic models on Bedrock.

```json theme={null}
"env": {
  "ANTHROPIC_BASE_URL": "http://localhost:8080/anthropic",
  "ANTHROPIC_AUTH_TOKEN": "your-virtual-key",
  "ANTHROPIC_DEFAULT_HAIKU_MODEL": "bedrock/global.anthropic.claude-haiku-4-5",
  "ANTHROPIC_DEFAULT_SONNET_MODEL": "bedrock/global.anthropic.claude-sonnet-4-6"
}
```

If you don't pin using CLI - you can pin these in UI. Go to Dashboard > Models > Model Providers > AWS Bedrock > Key. And add deployments

<Frame>
  <img src="https://mintcdn.com/bifrost/1DtqPkHgCpNaU3hi/media/cli/claude-bedrock-pinning.png?fit=max&auto=format&n=1DtqPkHgCpNaU3hi&q=85&s=24a21ee0bc4ef1c1209ae9d850263024" alt="Claude bedrock pinning" width="3362" height="2328" data-path="media/cli/claude-bedrock-pinning.png" />
</Frame>

#### Vertex

Update `settings.json` to pick Anthropic models on Vertex.

## 2. Using provider-specific model pinning (cont. 1)

```json theme={null}
"env": {
  "ANTHROPIC_BASE_URL": "http://localhost:8080/anthropic",
  "ANTHROPIC_AUTH_TOKEN": "your-virtual-key",
  "ANTHROPIC_DEFAULT_HAIKU_MODEL": "vertex/claude-haiku-4-5",
  "ANTHROPIC_DEFAULT_SONNET_MODEL": "vertex/claude-sonnet-4-6"
}
```

#### Azure

Update `settings.json` to pick Anthropic models on Azure.

```json theme={null}
"env": {
  "ANTHROPIC_BASE_URL": "http://localhost:8080/anthropic",
  "ANTHROPIC_AUTH_TOKEN": "your-virtual-key",
  "ANTHROPIC_DEFAULT_HAIKU_MODEL": "azure/claude-haiku-4-5",
  "ANTHROPIC_DEFAULT_SONNET_MODEL": "azure/claude-sonnet-4-6"
}
```

<Frame>
  <img src="https://mintcdn.com/bifrost/1DtqPkHgCpNaU3hi/media/cli/claude-azure-pinning.png?fit=max&auto=format&n=1DtqPkHgCpNaU3hi&q=85&s=0a46a5f0accf094e1d9ac7a4e374f62d" alt="Azure model  pinning" width="3268" height="2602" data-path="media/cli/claude-azure-pinning.png" />
</Frame>

<Warning>
  Azure-hosted models must support **tool use capabilities** for Claude Code to function properly. Verify tool calling support before
  configuring Azure models.
</Warning>

#### Other providers (OpenAI, Gemini, etc.)

You are not limited to Anthropic-family models. Any provider Bifrost supports can be pinned the same way — just prefix the model with the provider name:

```json theme={null}
"env": {
  "ANTHROPIC_BASE_URL": "http://localhost:8080/anthropic",
  "ANTHROPIC_AUTH_TOKEN": "your-virtual-key",
  "ANTHROPIC_DEFAULT_HAIKU_MODEL": "openai/gpt-5.5",
  "ANTHROPIC_DEFAULT_SONNET_MODEL": "vertex/gemini-3.1-pro"
}
```

<Warning>
  Whichever model you pin, it must support the **tool-calling features** the operations you intend to run rely on (file edits, bash, web
  search, computer use, citations). Non-Claude models might not implement Claude-specific server-side tools like `computer_use` — if your workflow needs those, try sticking to Claude-family models on a provider that fully supports them.
</Warning>
