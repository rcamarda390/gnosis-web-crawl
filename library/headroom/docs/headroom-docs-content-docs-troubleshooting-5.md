---
title: "Troubleshooting: Why the Unix socket route does not help (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Troubleshooting: Why the Unix socket route does not help (cont. 1)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting.md
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-4.md
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-6.md
---

# Troubleshooting

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Troubleshooting: Why the Unix socket route does not help (cont. 1).

## Why the Unix socket route does not help (cont. 1)

What remains: a transport that leaves ANTHROPIC_BASE_URL unset and does not set ANTHROPIC_UNIX_SOCKET — an HTTPS_PROXY CONNECT/MITM front end with a locally-generated CA trusted through NODE_EXTRA_CA_CERTS. That keeps the host genuinely api.anthropic.com and leaves subscription auth untouched: see Keep Remote Control with the HTTPS proxy route ([issue #1779](https://github.com/headroomlabs-ai/headroom/issues/1779)). headroom proxy --uds is still useful as a transport, just not for this.

The upstream request to allow loopback proxies is tracked at [anthropics/claude-code#76653](https://github.com/anthropics/claude-code/issues/76653).

ENABLE_TOOL_SEARCH is unaffected and can stay enabled for context-window savings while routing through Headroom.

## Server-managed settings unavailable through custom ANTHROPIC_BASE_URL

Symptom: Settings pushed from Admin Settings > Claude Code > Managed settings in the claude.ai console (server-managed settings) don't apply to sessions running through Headroom, even though they apply fine without the proxy.

Cause: This is a Claude-side gate, not a Headroom limitation. Per Anthropic's docs, server-managed settings require a direct connection to api.anthropic.com; if ANTHROPIC_BASE_URL is set to any non-default host — which is exactly what wrapping via Headroom does — Claude Code skips the settings fetch entirely for that session. The request never reaches Headroom, so there is no endpoint for Headroom to implement or proxy.

This is separate from the OS-level managed-settings.json file (macOS /Library/Application Support/ClaudeCode/, Linux /etc/claude-code/, Windows C:\Program Files\ClaudeCode\): that file is read straight from local disk at startup and is unaffected by ANTHROPIC_BASE_URL or Headroom. If that file isn't taking effect, the cause is unrelated to proxying (path, permissions, or JSON syntax) — check claude --debug-file <path> and search the log for Remote settings.

Fix: None available on the Headroom side — this is an intentional Anthropic security boundary (a proxy in the path could otherwise forge org policy). If your org relies on server-managed settings, deploy the same policy as [endpoint-managed settings](https://code.claude.com/docs/en/settings#settings-files) (MDM profile, Windows registry, or a local managed-settings.json) instead, since those are read locally and unaffected by proxying.

See [Server-managed settings platform availability](https://code.claude.com/docs/en/server-managed-settings#platform-availability) and [issue #3074](https://github.com/headroomlabs-ai/headroom/issues/3074).

## Compression Too Aggressive

Symptom: LLM responses are missing information that was in tool outputs.

```python
# 1. Keep more items
config = HeadroomConfig()
config.smart_crusher.max_items_after_crush = 50  # Default: 15

# 2. Disable SmartCrusher entirely
config.smart_crusher.enabled = False
```

headroom_tool_profiles has no effect in 0.37.0

  client.chat.completions.create(..., headroom_tool_profiles={...}) is
  accepted but not currently wired through TransformPipeline.apply() --
  the kwarg is documented in the pipeline's own docstring but never read
  in its body (headroom/transforms/pipeline.py), so passing it changes
  nothing. There is also no skip_compression key on the per-tool
  compression profile (CompressionProfile in headroom/config.py only
  has bias, min_k, max_k) -- passing a plain dict there would raise
  AttributeError if a code path did consume it. Use options 1 and 2
  above instead.
