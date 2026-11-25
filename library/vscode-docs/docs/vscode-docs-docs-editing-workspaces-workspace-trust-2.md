---
title: "Workspace Trust: Terminal"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/workspaces/workspace-trust.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Workspace Trust: Terminal."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust-3.md
---

# Workspace Trust

> Source: https://code.visualstudio.com/docs/editing/workspaces/workspace-trust.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workspace Trust: Terminal.

## Terminal

Shells can automatically execute code based on workspace contents, for example by sourcing .env files or running shell initialization scripts that reference the current directory. To protect against this, opening a [terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) is blocked by default when a folder is open in Restricted Mode.

If you try to open a terminal while in Restricted Mode, VS Code displays a prompt to confirm that you trust the folder. If you cancel the dialog, VS Code stays in Restricted Mode, and does not open the terminal.

If you configure your shell to prevent automatic code execution based on workspace contents, you can enable the setting(terminal.integrated.allowInUntrustedWorkspace) setting to allow terminals to open in Restricted Mode without a trust prompt.

## Tasks

VS Code [tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) can run scripts and tool binaries. Because task definitions are defined in the workspace .vscode folder, they are part of the committed source code for a repo and shared with every user of that repo. If someone creates a malicious task, it could be unknowingly run by anyone who cloned that repository.

If you try to run or even enumerate tasks (Tasks > Run Task) while in Restricted Mode, VS Code displays a prompt to confirm that you trust the folder and can continue executing the task. If you cancel the dialog, VS Code stays in Restricted Mode.

Workspace Trust Restricted Mode tasks dialog

## Debugging

Similar to running a VS Code task, debug extensions can run debugger binaries when launching a debug session. For that reason, [debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) is also disabled when a folder is open in Restricted Mode.

If you try to start a debug session (Debug > Start Debugging) while in Restricted Mode, VS Code displays a prompt to confirm that you trust the folder and can continue launching the debugger. If you cancel the dialog, VS Code stays in Restricted Mode, and does not start the debug session.

Workspace Trust Restricted Mode debugging dialog

## Workspace settings

Workspace [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) are stored in the .vscode folder at the root of your workspace, and are therefore shared by anyone who clones the workspace repository. Some settings contain paths to executables (for example, linter binaries), which if set to point to malicious code, could cause damage. For this reason, VS Code disables a set of workspace settings when running in Restricted Mode.

Workspace Trust editor workspace settings link

In the Workspace Trust editor, select the link for workspace settings that aren't being applied to bring up the Settings editor scoped by the @tag:requireTrustedWorkspace tag.

Settings editor scoped by the requireTrustedWorkspace tag in a restricted workspace
