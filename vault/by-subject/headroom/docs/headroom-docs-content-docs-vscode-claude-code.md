---
title: "Use Headroom with Claude Code in VS Code"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-claude-code.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Use Headroom with Claude Code in VS Code."
relates_to: ["headroom-docs-content-docs-vscode-claude-code-2"]
---

# Use Headroom with Claude Code in VS Code

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-claude-code.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Use Headroom with Claude Code in VS Code.

The official Claude Code extension for VS Code embeds Claude Code. Headroom can
route its Anthropic API requests through the same local compression proxy used by
`headroom wrap claude`, without changing your Anthropic sign-in or selected model.
Pass `--1m` when you want Headroom to persist Claude Code's client-owned 1M model
selector.

<Callout type="info" title="Using Claude Code in a terminal instead?">
Use `headroom wrap claude`. This page is specifically for Anthropic's official
Claude Code extension inside VS Code.
</Callout>

## Requirements

- VS Code 1.98 or newer
- Anthropic's official Claude Code extension, signed in and working
- Headroom with proxy dependencies: `pip install "headroom-ai[proxy]"`
- Loopback access to `127.0.0.1` from the VS Code extension host

Confirm that Claude Code works normally in VS Code before adding Headroom. This
makes authentication or extension problems easier to distinguish from proxy
configuration problems.

## Quick start

1. Open a terminal in the project you use with Claude Code.
2. Start Headroom:

```bash
headroom wrap vscode-claude
```

Headroom starts its proxy and adds two entries under `env` in the Claude Code
user settings file:

```json
{
  "env": {
    "ANTHROPIC_BASE_URL": "http://127.0.0.1:8787/p/your-project",
    "ENABLE_TOOL_SEARCH": "true"
  }
}
```

`ANTHROPIC_BASE_URL` changes the endpoint, not the selected model.
`ENABLE_TOOL_SEARCH` keeps Claude Code's on-demand tool loading enabled when it
uses a custom endpoint. Existing settings and prior values for both variables are
preserved for restoration. Headroom does not store or replace your Anthropic
credentials.

To opt into Claude Code's 1M context selector, run:

```bash
headroom wrap vscode-claude --1m
```

The command writes a top-level setting alongside `env`:

```json
{
  "model": "claude-opus-5[1m]"
}
```

The selected model is trimmed and receives one `[1m]` suffix. When no model is
selected, `HEADROOM_1M_MODEL` is used, followed by the built-in fallback. Headroom
stores the exact prior model presence and value in its sidecar, preserves that
snapshot across repeated runs, and restores it when you omit `--1m` or run
`headroom unwrap vscode-claude`.

3. After the first configuration, run **Developer: Reload Window** from the VS
Code Command Palette.
4. Keep the wrapper terminal running and use the Claude Code panel normally.

## Verify that it is working

While the wrapper is running:

1. Open `http://127.0.0.1:8787/health`; it should report a healthy proxy.
2. Send a message in the Claude Code panel.
3. Open the dashboard or proxy log whose locations are printed by the wrapper.
   Confirm that the request appears there; savings are recorded with each
   completed request.

If the health check succeeds but no request appears in the dashboard or proxy
log, reload the VS Code window and confirm that the extension host can reach the
same `127.0.0.1` as Headroom.

## Settings location

The default user settings file is `~/.claude/settings.json` on macOS and Linux,
or `%USERPROFILE%\.claude\settings.json` on Windows. `CLAUDE_CONFIG_DIR` is
respected when set. To target another profile explicitly:

```bash
headroom wrap vscode-claude --settings-file /path/to/.claude/settings.json
```

Use `--no-configure` to print the settings without editing a file. With
`--no-configure --1m`, the resolved top-level `model` is printed too and neither
the settings file nor the sidecar is written.

The proxy URL includes the current directory as the project attribution name.
Run the wrapper from the intended project directory. If you select another port,
for example `--port 8788`, Headroom writes that same port to the settings file.
