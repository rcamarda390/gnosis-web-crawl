---
title: "Configuration: SmartCrusher Configuration"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Configuration: SmartCrusher Configuration."
relates_to: ["headroom-docs-content-docs-configuration", "headroom-docs-content-docs-configuration-2", "headroom-docs-content-docs-configuration-4"]
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Configuration: SmartCrusher Configuration.

## SmartCrusher Configuration

Fine-tune JSON compression behavior:

```python
from headroom.transforms import SmartCrusherConfig

config = SmartCrusherConfig(
    # Maximum items to keep after compression
    max_items_after_crush=15,

    # Minimum tokens before applying compression
    min_tokens_to_crush=200,

    # Fraction of items always kept from the start/end
    first_fraction=0.3,
    last_fraction=0.15,

    # Variance threshold for statistical analysis
    variance_threshold=2.0,
)
```

## CacheAligner Configuration

Control prefix stabilization for provider cache hit rates:

```python
from headroom import CacheAlignerConfig

config = CacheAlignerConfig(
    # Enable/disable cache alignment
    enabled=True,

    # Use custom regex patterns instead of the built-in dynamic-content
    # detector (use_dynamic_detector=False activates date_patterns)
    use_dynamic_detector=False,
    date_patterns=[
        r"Today is \w+ \d+, \d{4}",
        r"Current time: .*",
    ],
)
```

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

The `RollingWindowConfig`, `IntelligentContextConfig`, and `ScoringWeights` classes are no longer part of Headroom. Context management now happens automatically inside the pipeline (live-zone-only compression).

## Claude 1M context window (`headroom wrap claude --1m`)

`headroom wrap claude --1m` opts a Claude Code session into Anthropic's 1M-token context window by selecting a `[1m]`-suffixed model id, which makes Claude Code send the `context-1m` beta header. The model that `--1m` targets is resolved in this order:

1. an explicit `--model` / `ANTHROPIC_MODEL` value (used as-is, with a `[1m]` suffix appended when missing),
2. otherwise `HEADROOM_1M_MODEL`, when set,
3. otherwise the built-in default (currently `claude-opus-5`).

Set `HEADROOM_1M_MODEL` to point `--1m` at a specific model without pinning `ANTHROPIC_MODEL` globally, so the default can follow a new Opus generation without a code change:

```bash
# Route --1m at a specific model for this shell / session
export HEADROOM_1M_MODEL=claude-opus-5
headroom wrap claude --1m
```

`HEADROOM_1M_MODEL` is a fallback only: an explicit `--model` or `ANTHROPIC_MODEL` always wins. The value may be given with or without the `[1m]` suffix; both `claude-opus-5` and `claude-opus-5[1m]` are accepted, and the suffix is added when absent.

For Claude Code's official VS Code extension, use the client-owned persisted
setting instead of `ANTHROPIC_MODEL`:

```bash
headroom wrap vscode-claude --1m
```

This writes the resolved model with exactly one `[1m]` suffix to the top-level
`model` setting in Claude Code's user settings and records the prior presence and
value in Headroom's reversible sidecar. Running the command without `--1m`
restores a model previously managed by Headroom; `headroom unwrap vscode-claude`
restores the model and proxy environment values together. Use
`--no-configure --1m` to print the setting without writing either file.

Claude Code and Anthropic own model support and account eligibility. Local tests
prove settings persistence and restoration, not a live entitled VS Code session
or a resulting 1M context window.
