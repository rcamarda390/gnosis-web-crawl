---
title: "Claude Code: Using provider-specific model pinning"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Code: Using provider-specific model pinning."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-8.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-10.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Code: Using provider-specific model pinning.

## Using provider-specific model pinning

This approach pins Claude Code's model aliases to specific provider and model identifiers. It behaves like Bifrost's [static aliasing](https://docs.getbifrost.ai/providers/aliasing-models.md#static-aliasing): the value you set is the exact target Bifrost forwards to. You can pin any model on any provider configured in Bifrost, as long as the model supports the tool calling Claude Code needs.

> [tab] Anthropic
>
> Anthropic models do not need a provider prefix.
>
> ```json theme={null}
> "env": {
>   "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-4-8",
>   "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-4-6",
>   "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-4-5"
> }
> ```

> [tab] Bedrock
>
> ```json theme={null}
> "env": {
>   "ANTHROPIC_DEFAULT_SONNET_MODEL": "bedrock/global.anthropic.claude-sonnet-4-6",
>   "ANTHROPIC_DEFAULT_HAIKU_MODEL": "bedrock/global.anthropic.claude-haiku-4-5"
> }
> ```
>
> You can also pin deployments in the dashboard under Models → Model Providers → AWS Bedrock → your key.
>
> Claude bedrock pinning

> [tab] Vertex
>
> ```json theme={null}
> "env": {
>   "ANTHROPIC_DEFAULT_SONNET_MODEL": "vertex/claude-sonnet-4-6",
>   "ANTHROPIC_DEFAULT_HAIKU_MODEL": "vertex/claude-haiku-4-5"
> }
> ```

> [tab] Azure
>
> ```json theme={null}
> "env": {
>   "ANTHROPIC_DEFAULT_SONNET_MODEL": "azure/claude-sonnet-4-6",
>   "ANTHROPIC_DEFAULT_HAIKU_MODEL": "azure/claude-haiku-4-5"
> }
> ```
>
> Azure model pinning
>
> Azure-hosted models must support tool use for Claude Code to work. Verify tool-calling support before pinning.

## Using provider-specific model pinning (cont. 1)

> [tab] Other providers
>
> Prefix the model with the provider name:
>
> ```json theme={null}
> "env": {
>   "ANTHROPIC_DEFAULT_SONNET_MODEL": "vertex/gemini-3.1-pro",
>   "ANTHROPIC_DEFAULT_HAIKU_MODEL": "openai/gpt-5.5"
> }
> ```
>
> Non-Claude models might not implement Claude-specific server-side tools such as computer use. Anthropic does not support routing Claude Code to non-Claude models; use a Claude-family model when a workflow depends on those tools.

## Choose a model at launch or mid-session

```bash theme={null}
claude --model claude-opus-4-8
claude --model bedrock/global.anthropic.claude-sonnet-4-6
```

Inside a session, /model <name> switches to any provider and model configured in Bifrost, for example /model vertex/claude-haiku-4-5 or /model openai/gpt-5.5. Run /model without arguments to see the current model.

Claude Code can also add Bifrost's models to the /model picker. Set CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1; Claude Code then reads /anthropic/v1/models at startup and lists IDs that contain claude or anthropic. Bifrost CLI enables this automatically for sessions it launches.
