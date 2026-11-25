---
title: "Claude Code: Auto mode classifier compatibility"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Code: Auto mode classifier compatibility."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-9.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-11.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Code: Auto mode classifier compatibility.

## Auto mode classifier compatibility

Claude Code can perform eligible auto mode classifier checks on the server without separate classifier requests. This requires both a supported Claude Code model name and an upstream platform that has server-side checks enabled.

When you use a Bifrost model alias, keep a recognizable Claude model name in the value sent by Claude Code. Provider prefixes are supported, so values such as bedrock/claude-sonnet-5-5 can work. An arbitrary alias such as sonnet-model can route to the same model in Bifrost but may not be recognized by Claude Code as an auto mode-compatible model.

For Bedrock models that require an inference profile, you can expose a recognizable alias from the Bedrock key and map it to the profile ID:

```text theme={null}
Claude Code model: bedrock/claude-sonnet-5-5
Bedrock key alias: claude-sonnet-5-5
Inference profile: global.anthropic.claude-sonnet-5-5
```

The exact profile name depends on the AWS account and region. Use a profile that the configured credentials can invoke.

> [!NOTE]
>
> Model naming is only one eligibility check. Anthropic enables server-side checks by platform, region, and credential. A correctly named model can still use local classifier requests if the upstream platform has not enabled the feature for that environment.

To verify the active session, run /status in Claude Code. Auto mode server should read Enabled. If Claude Code reports that the session is not eligible:

1. Confirm /model shows the intended provider and recognizable Claude model name.
2. Confirm the provider key maps that alias to a callable deployment or inference profile.
3. Check whether the upstream response contains delta.safeguard_results.
4. Make sure CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS is not set to 1.

## Auto mode classifier compatibility (cont. 1)

If the upstream platform does not support server-side checks, set CLAUDE_CODE_AUTO_MODE_SERVER=0 to suppress the notice and use Claude Code's local classifier. Those classifier requests remain billable. Anthropic documents the current behavior and version requirements in [Auto mode classifier request charges](https://code.claude.com/docs/en/auto-mode-classifier-billing).

## Provider compatibility

Bifrost lets Claude Code talk to any model on any provider it's configured for. The only hard requirement is that the model you pick properly supports tool calling for the operations you intend to perform. Claude Code relies heavily on tool use for file edits, bash, code editing, web search, computer use, and citations.

* Claude-specific server-side tools (web_search, computer_use, citations) are only available on Claude-family models on providers that expose them. Non-Claude models might silently lack these capabilities.
* Streaming tool-call arguments must be implemented correctly by the upstream. Some providers (notably OpenRouter at the time of writing) do not stream function-call arguments properly. Tool calls arrive with empty arguments fields and Claude Code fails on file operations. If this happens, switch to a different provider in your Bifrost configuration.
* Azure-hosted models must explicitly support tool use; verify before pinning.

If a tool call isn't executing as expected, swap to a known-good model (for example claude-sonnet-4-6 direct from Anthropic) to confirm the issue is provider- or model-specific rather than Bifrost configuration.

## Using Bifrost as an MCP Gateway

Bifrost can also act as an [MCP server](https://docs.getbifrost.ai/mcp/overview.md#bifrost-as-an-mcp-gateway), aggregating every MCP tool you've connected (filesystem, GitHub, web search, databases, etc.) behind a single /mcp endpoint. Pointing Claude Code at it means one config entry instead of N, plus per-VK tool filtering, centralized governance, and observability for every tool call.
