---
title: "Configuration: Context Window Management"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Configuration: Context Window Management."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-3.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-5.md
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Configuration: Context Window Management.

## Context Window Management

Context management is now automatic. Use per-request overrides to control behavior:

```python
response = client.chat.completions.create(
    model="gpt-4o",
    messages=messages,
    # Reserve tokens for model output
    headroom_output_buffer_tokens=4000,
    # Keep last N turns uncompressed
    headroom_keep_turns=3,
)
```

The RollingWindowConfig, IntelligentContextConfig, and ScoringWeights classes are no longer part of Headroom. Context management now happens automatically inside the pipeline (live-zone-only compression).

## Claude 1M context window (headroom wrap claude --1m)

headroom wrap claude --1m opts a Claude Code session into Anthropic's 1M-token context window by selecting a [1m]-suffixed model id, which makes Claude Code send the context-1m beta header. The model that --1m targets is resolved in this order:

1. an explicit --model / ANTHROPIC_MODEL value (used as-is, with a [1m] suffix appended when missing),
2. otherwise HEADROOM_1M_MODEL, when set,
3. otherwise the built-in default (currently claude-opus-5).

Set HEADROOM_1M_MODEL to point --1m at a specific model without pinning ANTHROPIC_MODEL globally, so the default can follow a new Opus generation without a code change:

```bash
# Route --1m at a specific model for this shell / session
export HEADROOM_1M_MODEL=claude-opus-5
headroom wrap claude --1m
```

HEADROOM_1M_MODEL is a fallback only: an explicit --model or ANTHROPIC_MODEL always wins. The value may be given with or without the [1m] suffix; both claude-opus-5 and claude-opus-5[1m] are accepted, and the suffix is added when absent.

For Claude Code's official VS Code extension, use the client-owned persisted
setting instead of ANTHROPIC_MODEL:

```bash
headroom wrap vscode-claude --1m
```

This writes the resolved model with exactly one [1m] suffix to the top-level
model setting in Claude Code's user settings and records the prior presence and
value in Headroom's reversible sidecar. Running the command without --1m
restores a model previously managed by Headroom; headroom unwrap vscode-claude
restores the model and proxy environment values together. Use
--no-configure --1m to print the setting without writing either file.

Claude Code and Anthropic own model support and account eligibility. Local tests
prove settings persistence and restoration, not a live entitled VS Code session
or a resulting 1M context window.

## Pipeline Extensions

Use a headroom.pipeline_extension entry point when you need to normalize or annotate requests before they leave Headroom. The PRE_SEND stage is the right place for provider-specific request cleanup, such as turning content: null into content: "" for upstreams that reject OpenAI-spec tool-call messages.

```python
from headroom.pipeline import PipelineEvent, PipelineStage

class NormalizeNullContent:
    def on_pipeline_event(self, event: PipelineEvent) -> PipelineEvent:
        if event.stage is not PipelineStage.PRE_SEND or not event.messages:
            return event

        for message in event.messages:
            if (
                message.get("role") == "assistant"
                and message.get("content") is None
                and message.get("tool_calls")
            ):
                message["content"] = ""

        return event
```

Register it in pyproject.toml:

```toml
[project.entry-points."headroom.pipeline_extension"]
normalize_null_content = "my_pkg.normalize:NormalizeNullContent"
```

If the upstream base URL itself must vary per request, use the x-headroom-base-url override header in addition to the normalization hook.
