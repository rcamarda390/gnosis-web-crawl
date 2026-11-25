---
title: "Manage approvals and permissions: Claude permission modes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/approvals.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage approvals and permissions: Claude permission modes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals-7.md
---

# Manage approvals and permissions

> Source: https://code.visualstudio.com/docs/agents/run/approvals.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage approvals and permissions: Claude permission modes.

## Claude permission modes

In a [Claude harness session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md), the permission mode controls when the agent asks before editing files or using other tools. These modes are specific to the Claude harness, rather than the Copilot permission levels described above.

Open Approvals in the chat input to choose a mode. You can change it during the session as your task or review needs change.

| Mode | Approval behavior |
|---|---|
| Ask Before Edits (default) | Claude asks before editing files. |
| Edit Automatically | File edits proceed without confirmation. Claude asks before using other tools. |
| Plan Mode | Claude outlines the work before making changes. |
| Auto Mode | Claude decides which tool operations need your confirmation. |
| Bypass Permissions | File edits, terminal commands, and other tool calls run without asking. |

Choose Edit Automatically if you want to skip prompts for file edits but still review other tool actions. Choose Auto Mode if you want Claude to decide which actions need review. Auto Mode can still ask for confirmation, and its assessment can make mistakes.

> [!CAUTION]
> Bypass Permissions removes the opportunity to review tool calls before they run. An agent mistake or prompt injection can cause unintended file changes, command execution, or actions on external services. Use this mode only in an isolated environment where you understand these risks.

## Codex approval presets

In a Codex harness session, an approval preset determines both what the agent can access and who reviews requests for additional access. Changing the preset can therefore change the sandbox restrictions, not just whether you see approval prompts.

Use the permissions picker in the chat input to choose a preset. The following options apply to the experimental [direct Codex integration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). If you installed the OpenAI Codex extension instead, use that extension's permission controls.

| Preset | What the agent can access | Who reviews requests |
|---|---|---|
| Default Permissions | Read and edit workspace files and run routine commands within the sandbox. | You review requests for additional access, such as using the network. |
| Auto-Review | The same workspace sandbox as Default Permissions. | An automatic reviewer assesses requests instead of prompting you. |
| Full Access | Disk and network access without the Codex sandbox restrictions. | No approval prompt. |

Keep Default Permissions to review requests for access beyond the sandbox yourself. Choose Auto-Review to delegate those decisions to an automatic reviewer while keeping the same initial sandbox restrictions. The reviewer can make mistakes; Auto-Review isn't a guarantee that every approved action is safe.

If you switch to or from Full Access while a turn is running, select Apply Now in the confirmation dialog to stop that turn and continue with the new preset. Otherwise, the change applies with your next message after the turn finishes.

> [!CAUTION]
> Full Access turns off the Codex sandbox and skips approval prompts. An agent mistake or prompt injection can cause unintended changes outside your workspace or actions on external services. Operating system permissions still apply, but they don't provide the same isolation as the sandbox.

## Local harness (deprecated)

The deprecated Local harness feature(local-harness) uses the editor's tool approval controls and integrated terminal. Its permission levels and saved approvals differ from Copilot sessions. Use the guidance below for existing Local workflows. For new work, see [Move to Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md).
