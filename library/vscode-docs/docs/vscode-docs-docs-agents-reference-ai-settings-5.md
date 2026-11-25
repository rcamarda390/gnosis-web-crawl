---
title: "AI settings reference: Chat models and context (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Chat models and context (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-6.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Chat models and context (cont. 1).

## Chat models and context (cont. 1)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.sendElementsToChat.attachCSS)<br/>Include CSS styles when adding elements from the integrated browser to chat context. | true |
| setting(chat.sendElementsToChat.attachImages)<br/>Include images when adding elements from the integrated browser to chat context. | true |
| setting(workbench.browser.enableChatTools)<br/>Enable [browser tools](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md) that let agents interact with pages in the integrated browser. | true |
| setting(chat.agentHost.browserUse.enabled) _(Preview)_<br/>Offer [browser use](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md) for local Copilot sessions to work in Chrome or Edge. Requires the browser extension, Node.js 22 or later, and plugin enablement. Restart VS Code after changing this setting. | false |
| setting(chat.useClaudeMdFile)<br/>Enable or disable using CLAUDE.md files as always-on custom instructions. | true |
| setting(chat.useNestedAgentsMdFiles) feature(nested-agents-md-files)<br/>List AGENTS.md files in workspace subfolders for on-demand loading in Local harness sessions feature(local-harness). Requires setting(chat.useAgentsMdFile) to be enabled. Does not affect other harnesses. | false |
| setting(github.copilot.chat.customOAIModels) _(Deprecated)_<br/>Configure custom OpenAI-compatible models for chat. Deprecated in favor of the [Custom Endpoint](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) provider, which supports Chat Completions, Responses, and Messages APIs. | [] |
| setting(chat.utilityModel)<br/>Override the language model used for built-in [utility flows](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md), such as generating titles, summaries, and fallback responses. | "Default" |

## Chat models and context (cont. 2)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.utilitySmallModel)<br/>Override the language model used for fast, lightweight [utility flows](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md), such as commit messages, pull request titles and descriptions, rename suggestions, and intent detection. A fast, inexpensive model is recommended. | "Default" |
| setting(chat.byokUtilityModelDefault)<br/>Control which model built-in [utility flows](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) use when the main agent model is a [BYOK](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) model. Choose the main agent model, GitHub Copilot utility models, or no default utility model. Has no effect when the main agent model is provided by GitHub Copilot. | "GitHub Copilot" |
