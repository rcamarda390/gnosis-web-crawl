---
title: "Workspace Trust: Settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/workspaces/workspace-trust.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Workspace Trust: Settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust-5.md
---

# Workspace Trust

> Source: https://code.visualstudio.com/docs/editing/workspaces/workspace-trust.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workspace Trust: Settings.

## Settings

Below are the available Workspace Trust settings:

* setting(security.workspace.trust.enabled) - Enable Workspace Trust feature. Default is true.
* setting(security.workspace.trust.startupPrompt) - Whether to show the Workspace Trust dialog on startup. Default is never, so new folders open in Restricted Mode with a trust banner instead of an upfront dialog. Set it to once to be prompted the first time you open a distinct folder or workspace.
* setting(security.workspace.trust.emptyWindow) - Whether to always trust an empty window (no open folder). Default is true.
* setting(security.workspace.trust.untrustedFiles) - Controls how to handle loose files in a workspace. Default is to prompt.
* setting(extensions.supportUntrustedWorkspaces) - Override extension Workspace Trust declarations. Either true or false.
* setting(security.workspace.trust.banner) - Controls when the Restricted Mode banner is displayed. Default is untilDismissed.

## Command-line switch

You can disable Workspace Trust via the VS Code command line by passing --disable-workspace-trust. This switch only affects the current session.

## Next steps

Learn more at:

* [Workspace Trust Extension Guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-workspace-trust.md) - Learn how extension authors can support Workspace Trust.
* [What is a VS Code "workspace"?](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspaces.md) - Find out more details about the VS Code "workspace" concept.
* [GitHub Repositories extension](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md) - Work directly on a repository without cloning the source code to your local machine.

## Can I still edit my source code in Restricted Mode?

Yes, you can still browse and edit source code in Restricted Mode. Some language features may be disabled, but text editing is always supported.

## Where did my installed extensions go?

In Restricted Mode, any extension that doesn't support Workspace Trust will be disabled, and all UI elements such as Activity bar icons and commands will not be displayed.

You can override an extension's Workspace Trust support level with the setting(extensions.supportUntrustedWorkspaces) setting but do so with care. Enabling extensions has more details.

## Can I disable the Workspace Trust feature?

You can but it is not recommended. If you don't want VS Code to check for Workspace Trust when opening a new folder or repository, you can set setting(security.workspace.trust.enabled) to false. VS Code will then behave as it did before the 1.57 release.

## How do I untrust a folder/workspace?

Bring up Workspace Trust editor (Workspaces: Manage Workspace Trust from the Command Palette) and select the Don't Trust button. You can also remove the folder from the Trusted Folders & Workspaces list.

## Why don't I see the "Don't Trust" button?

If you don't see the Don't Trust button in the Workspace Trust dialog, the folder's trust level may be inherited from a parent folder. Review the Trusted Folders & Workspaces list to check if a parent folder has enabled Workspace Trust.

Some workflows such as connecting to a [GitHub Codespace](by-subject/vscode-docs/docs/vscode-docs-docs-remote-codespaces.md) or [attaching to a running Docker container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md) are automatically trusted since these are managed environments to which you should already have a high level of trust.

## What does Workspace Trust protect against?

Many features of VS Code allow third-party tools and extensions to run automatically, such as linting or format on save, or when you do certain operations like compiling code or debugging. An unethical person could craft an innocent looking project that would run malicious code without your knowledge and harm your local machine. Workspace Trust provides an extra layer of security by trying to prevent code execution while you are evaluating the safety and integrity of unfamiliar source code.
