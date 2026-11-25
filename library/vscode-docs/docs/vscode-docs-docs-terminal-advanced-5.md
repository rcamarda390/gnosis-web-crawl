---
title: "Terminal Advanced: Remote development"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/terminal/advanced.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Terminal Advanced: Remote development."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-advanced.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-terminal-advanced-4.md
---

# Terminal Advanced

> Source: https://code.visualstudio.com/docs/terminal/advanced.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminal Advanced: Remote development.

## Remote development

This section outlines topics specific to when VS Code is connected to a remote machine using a VS Code [Remote Development](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) extension.

### Local terminals in remote windows

The default *local* terminal profile can be launched in remote windows with the Terminal: Create New Integrated Terminal (Local) command via the Command Palette. Currently, non-default profiles cannot be launched from remote windows.

### Reducing remote input latency (Preview)

Local echo is a feature that helps mitigate input latency on remote windows. It writes the keystrokes in the terminal in a dimmed color before the result is confirmed by the remote. By default, the feature starts running when latency is detected to be above 30 ms and the timing can be configured with setting(terminal.integrated.localEchoLatencyThreshold). The color of the unconfirmed characters is defined by setting(terminal.integrated.localEchoStyle).

Local echo disables itself dynamically depending on the active program in the terminal. This is controlled by setting(terminal.integrated.localEchoExcludePrograms), which defaults to ['vim', 'vi', 'nano', 'tmux']. It's recommended that you disable the feature for any application or shell that is highly dynamic and/or does a lot of reprinting of the screen when typing.

To disable the feature completely, use:

```json
{
  "terminal.integrated.localEchoEnabled": false
}
```
