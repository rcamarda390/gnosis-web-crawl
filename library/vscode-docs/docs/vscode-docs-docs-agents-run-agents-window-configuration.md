---
title: "Configure the Agents window"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure the Agents window."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration-2.md
---

# Configure the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure the Agents window.

The Agents window uses the AI providers and accounts configured in VS Code. It shares settings and the default profile with the main VS Code window. This article describes the shared account options and the window-specific layout, editor, setting, and extension configuration.

For instructions about starting and working with sessions, see [Use the Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

## Manage AI providers and accounts

The Agents window uses the accounts and model credentials available in VS Code:

* GitHub Copilot: select the account icon in the top-right corner, and then sign in to GitHub. To switch accounts, sign out and then authenticate with a different GitHub account.
* Claude: configure a Claude API key or another supported bring-your-own-key (BYOK) option for Claude.
* Codex: select the account icon, and then select Sign in to ChatGPT.
* Bring your own key (BYOK): add a model in the Language Models editor and enable setting(chat.agentHost.byokModels.enabled) to make it available in the desktop Agents window. Learn how to [configure BYOK models](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

For account requirements, billing options, and integration setup, see [Agent harness requirements and setup](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

> [!NOTE]
> Claude and Codex harnesses are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits them. Separate provider credentials don't override that restriction. Contact the IT team that deployed the settings to discuss access.

Claude, ChatGPT-backed Codex, and BYOK models can run in the desktop Agents window without GitHub sign-in when you configure the supported provider credentials. Features that require GitHub authentication prompt you to sign in when needed. The browser-based Agents window always requires GitHub sign-in.

## Configure settings for the Agents window

The Agents window shares all of your VS Code settings. To use different behavior in the Agents window and the editor window, override individual settings for the Agents window without affecting the main VS Code setup.

To override a setting for the Agents window only, edit your settings file and scope the value under the Agents window section. Open the Settings editor (kb(workbench.action.openSettings)) from the Agents window to see which scope a setting applies to.

Screenshot showing the Settings editor open in the Agents window, with the different scopes for settings highlighted.

### Configure word wrap for code editors

feature(agents-window-word-wrap)

Control how code editors in the Agents window wrap long lines with setting(sessions.editor.wordWrap). This setting has the following values:

* inherit (default): Follow the setting(editor.wordWrap) setting.
* on: Wrap lines at the editor viewport width.
* off: Never wrap lines.

To change this setting from a code editor, select More Actions (...) > Word Wrap. To temporarily override word wrapping for the current file, use kb(editor.action.toggleWordWrap). This keyboard shortcut doesn't change setting(sessions.editor.wordWrap).

This setting doesn't affect diff editors in the Changes view. To configure word wrapping in those editors, see [Configure word wrap in diff editors](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).
