---
title: "Claude Code: Auto mode classifier compatibility (cont. 1)"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Claude Code: Auto mode classifier compatibility (cont. 1)."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-10.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-12.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Claude Code: Auto mode classifier compatibility (cont. 1).

## Auto mode classifier compatibility (cont. 1)

If the upstream platform does not support server-side checks, set CLAUDE_CODE_AUTO_MODE_SERVER=0 to suppress the notice and use Claude Code's local classifier. Those classifier requests remain billable. Anthropic documents the current behavior and version requirements in [Auto mode classifier request charges](https://code.claude.com/docs/en/auto-mode-classifier-billing).

## Gateway review on other models

When Claude Code requests the dangerous_tool_use safeguard, Bifrost uses the serving model’s native review if supported. To review calls on other models, set a default classifier in config.json. For example:

```json theme={null}
{
  "client": {
    "safeguards_classifier": {
      "classifier": { "provider": "openai", "model": "gpt-4.1-mini" },
      "reviewer": { "provider": "openrouter", "model": "anthropic/claude-sonnet-4" }
    }
  }
}
```

In the UI, select the provider first, then the model. Each role stores its provider and full model ID separately. In the example above, OpenRouter receives anthropic/claude-sonnet-4.

The same pair can be configured under providers.<provider>.safeguards_classifier. Each model checks its request header (x-bf-safeguard-stage1-classifier or x-bf-safeguard-stage2-classifier), then the shared x-bf-safeguard-classifier header, the serving provider's settings, and finally the client defaults. Header overrides use provider/full-model-id. Both models must resolve. Otherwise Claude Code can use its client-side classifier, configurable with CLAUDE_CODE_AUTO_MODE_MODEL.

The classifier model scores the potential harm of each proposed tool call. A native Decisions model answers one ten-level score question per call in a single request, and any native Decisions model, TypeSafe included, can be the classifier. Text models use separate requests unless Decisions emulation is enabled. For scores of 50 or above, the reviewer model checks the action against the user's authorization and the applicable policy. A final score of 50 or above flags the action. An unsuccessful review returns an unavailable verdict for the affected tool. Classifier calls use the caller's model access and are billed as child requests. Routing rules and model routers do not apply to them, so they always reach the configured models.

## Gateway review on other models (cont. 1)

Text and tool events stream immediately. The final message delta carries all verdicts. The configured classifier providers can receive user messages, tool arguments, project instructions from CLAUDE.md, auto-mode rules, usernames, local paths, and git information. Assistant prose, thinking, and tool results are excluded from the classifier transcript.

## Provider compatibility

Bifrost lets Claude Code talk to any model on any provider it's configured for. The only hard requirement is that the model you pick properly supports tool calling for the operations you intend to perform. Claude Code relies heavily on tool use for file edits, bash, code editing, web search, computer use, and citations.

* Claude-specific server-side tools (web_search, computer_use, citations) are only available on Claude-family models on providers that expose them. Non-Claude models might silently lack these capabilities.
* Streaming tool-call arguments must be implemented correctly by the upstream. Some providers (notably OpenRouter at the time of writing) do not stream function-call arguments properly. Tool calls arrive with empty arguments fields and Claude Code fails on file operations. If this happens, switch to a different provider in your Bifrost configuration.
* Azure-hosted models must explicitly support tool use; verify before pinning.

If a tool call isn't executing as expected, swap to a known-good model (for example claude-sonnet-4-6 direct from Anthropic) to confirm the issue is provider- or model-specific rather than Bifrost configuration.
