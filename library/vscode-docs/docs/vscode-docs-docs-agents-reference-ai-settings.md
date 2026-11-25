---
title: "AI settings reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-2.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference.

This article lists the configuration settings for the AI features and agents in Visual Studio Code. For general information about working with settings in VS Code, refer to [User and workspace settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

The team is continuously working on improving the AI features in VS Code and adding new functionality. Some features are still experimental. Try them out and share your feedback in [our issues](https://github.com/microsoft/vscode/issues). Get more info about the [feature lifecycle in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

> [!TIP]
> If you don't yet have a Copilot subscription, you can use Copilot for free by signing up for the [Copilot Free plan](https://github.com/github-copilot/signup) and get a monthly allowance of inline suggestions and AI credits.

> [!NOTE]
> Claude and Codex harnesses are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), including managed permission or sandbox settings, unless your administrator explicitly permits them. Enabling their user settings does not override that restriction. Contact the IT team that deployed the settings to discuss access. If you don't know the owner, ask your IT help desk to find the responsible administrator.

Use the following links to jump to the settings for a specific area:

## AI settings reference (continued 1)

* Core AI features: general, code editing, chat, agents, agent sessions, and inline chat.
* Agent customization: migration, custom instructions, prompt files, custom agents, agent skills, marketplace and connectors, and agent plugins.
* Other AI features: code review, source control, observability, debugging, testing, notebooks, voice and dictation, and accessibility.

## General settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.commandCenter.enabled)<br/>Controls whether to show the Chat menu in the VS Code title bar. | true |
| setting(workbench.settings.showAISearchToggle)<br/>Enable searching settings with AI in the Settings editor. | true |
| setting(workbench.commandPalette.experimental.askChatLocation) _(Experimental)_<br/>Controls where the Command Palette should ask chat questions. | "chatView" |
| setting(search.searchView.semanticSearchBehavior) _(Preview)_<br/>Configure when to run semantic search in the Search view: manually (default), when no text search results are found, or always. | "manual" |
| setting(search.searchView.keywordSuggestions) _(Preview)_<br/>Controls whether to show keyword suggestions in the Search view. | false |
| setting(chat.disableAIFeatures)<br/>Disable and hide built-in AI features in VS Code, such as chat and inline suggestions, and disable the Copilot extensions. | false |
