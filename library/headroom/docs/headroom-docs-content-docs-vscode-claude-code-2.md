---
title: "Use Headroom with Claude Code in VS Code: Stop and undo"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-claude-code.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Use Headroom with Claude Code in VS Code: Stop and undo."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-vscode-claude-code.md
---

# Use Headroom with Claude Code in VS Code

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/vscode-claude-code.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use Use Headroom with Claude Code in VS Code: Stop and undo.

## Stop and undo

Press Ctrl+C to stop the proxy. The endpoint remains configured so requests
fail closed rather than silently bypassing Headroom while it is stopped. Restart
it with headroom wrap vscode-claude before using Claude Code again.

Restore the values that existed before Headroom configured the extension:

```bash
headroom unwrap vscode-claude
```

Headroom records the two environment values it owns and, when --1m is active,
the model snapshot in a sidecar next to the Claude settings file. It refuses
malformed settings or conflicting edits rather than overwriting them. Unrelated
Claude settings are preserved.

If you used --settings-file during setup, pass the same option when undoing it:

```bash
headroom unwrap vscode-claude --settings-file /path/to/.claude/settings.json
```

## Remote development

For Dev Containers, SSH, or WSL, 127.0.0.1 must refer to the environment where
the Claude Code process runs. Run Headroom there or forward the selected port,
and pass that environment's Claude settings file with --settings-file when
automatic discovery does not match it.

## Troubleshooting

- Check http://127.0.0.1:8787/health while the wrapper is running.
- Run headroom wrap vscode-claude --port 8788 if port 8787 is occupied.
- Reload the VS Code window after changing Claude Code settings.
- Keep the wrapper process running for the entire Claude Code session. A stopped
  proxy intentionally does not fall back to a direct Anthropic connection.
- If configuration reports a conflict, inspect ~/.claude/settings.json; Headroom
  will not replace a managed value that changed after setup.
- If you use CLAUDE_CONFIG_DIR, launch Headroom from an environment where it is
  set to the same value used by Claude Code.
- This integration is for the Claude Code extension, not the Claude desktop app.

Claude Code and Anthropic decide whether the selected model and account can use
the 1M tier. Local settings tests prove persistence and restoration only; they do
not prove a live entitled VS Code session, extension behavior, or a 1M context
window.
