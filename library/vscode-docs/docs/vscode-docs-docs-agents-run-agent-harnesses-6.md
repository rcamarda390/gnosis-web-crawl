---
title: "Choose an agent harness: Use canvases with the Copilot harness"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Choose an agent harness: Use canvases with the Copilot harness."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses-7.md
---

# Choose an agent harness

> Source: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Choose an agent harness: Use canvases with the Copilot harness.

## Use canvases with the Copilot harness

feature(canvases)

Canvases are interactive visual surfaces shared by you and the agent in supported Copilot sessions, including remote Agent Host sessions in the Agents window. For prerequisites and steps to find, open, and manage canvases, see [Use canvases with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-canvases.md).

## What is the difference between Local and Copilot?

Both harnesses can run on your machine. Local feature(local-harness) uses VS Code's built-in proprietary agent harness and works in VS Code's extension host. Copilot uses the Microsoft Copilot SDK, which is the agent experience shared consistently across GitHub Copilot products.

Both harnesses support tools, model selection, and agent customizations, but the available capabilities and configuration differ.

The Copilot harness provides these benefits:

* A shared runtime across Copilot products: core capabilities and behavior are more consistent across VS Code, GitHub Copilot CLI, and the GitHub Copilot app.

* Continuity between interfaces and machines: you can continue the same live session in the Chat view, the Agents window, and other GitHub Copilot interfaces. You can also [connect remotely from another machine](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) while the session continues to run on its host. Local sessions are available only in the editor's Chat view.

* Work independent of an editor window: ongoing work can continue after you close the editor window, while the Agent Host remains running. Closing a Local harness session's editor window stops its ongoing work.

## Which harness should I choose?

Start with Copilot for day-to-day coding and agent tasks, especially when you want to continue work between the Chat view and Agents window, or keep work running after closing an editor window.

If your workflow depends on specific tools or customizations that aren't supported by the Copilot harness, please [let us know](https://github.com/microsoft/vscode/issues). Before moving an existing workflow, check [tool availability](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md), [MCP configuration compatibility](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md), and [hook compatibility](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md).

## Can I keep the Local harness available while migrating?

Yes, when organization controls permit it, until its removal in February 2027. Use the Local harness only while you adapt integrations that depend on it. Start a new session in the editor's Chat view and select Local feature(local-harness) from Session Target. The Local harness is not available in the Agents window.

For an unmanaged editor, the following experimental settings make Local visible and turn off automatic Copilot preference:

```json
{
    "chat.editor.localAgent.enabled": true,
    "chat.defaultToCopilotHarness": false,
    "chat.editor.preferCopilotHarness": false
}
```

An organization policy can override user settings. Starting with version 1.142, administrators can set vscode.temporaryDefaultToLocalHarness to true in [enterprise-managed settings](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md). This temporary control keeps the Local harness available and suppresses automatic Copilot routing, including routing triggered by managed sandbox and permission settings. It preserves explicit, remembered, and current harness choices. Starting with version 1.143, vscode.temporaryAllowLocalHarness: false prohibits Local, Claude, and Codex and overrides that temporary default.

> [!WARNING]
> Local does not enforce runtime-only sandbox and permission rules. Administrators must review the security impact before using the temporary Local default. Copilot harness sessions continue to enforce those rules.

For customization-specific blockers and next steps, see the [migration FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).
