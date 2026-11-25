---
title: "Inline suggestions from GitHub Copilot in VS Code: Enable or disable inline suggestions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/ai-powered-suggestions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Inline suggestions from GitHub Copilot in VS Code: Enable or disable inline suggestions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions-4.md
---

# Inline suggestions from GitHub Copilot in VS Code

> Source: https://code.visualstudio.com/docs/editing/ai-powered-suggestions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Inline suggestions from GitHub Copilot in VS Code: Enable or disable inline suggestions.

## Enable or disable inline suggestions

You can enable or disable inline suggestions either for all languages or for specific languages only. To enable or disable inline suggestions, select the Copilot menu in the Status Bar, and then check or uncheck the options to enable or disable inline suggestions. The option to disable inline suggestions for a specific language is dependent on the language of the active editor.

Screenshot of the Copilot menu in the Status Bar with Snooze and Cancel Snooze buttons.

Alternatively, modify the setting(github.copilot.enable) setting in the Settings editor. Add an entry for each language you want to enable or disable inline suggestions for. To enable or disable inline suggestions for all languages, set the value for * to true or false.

To temporarily disable all inline suggestions in the editor, select the Copilot menu in the Status Bar, and then select the Snooze button to increment the snooze time by five minutes. To resume inline suggestions, select the Cancel Snooze button in the Copilot menu.

Alternatively, use the Snooze Inline Suggestions and Cancel Snooze Inline Suggestions commands in the Command Palette.

## Use inline suggestions on metered connections

When VS Code treats your network connection as metered, GitHub Copilot does not start new automatic ghost text or next edit suggestion requests. Requests already in progress continue.

You can still request a suggestion explicitly. Run the Trigger Inline Suggestion command from the Command Palette.

This behavior applies only to the built-in Copilot provider. It does not change how local-only or third-party completion providers behave.

## Change the AI model for suggestions

Different Large Language Models (LLMs) are trained on different types of data and might have different capabilities and strengths. Learn more about how to [choose between different AI language models](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) in VS Code.

To change the language model that is used for generating ghost text suggestions in the editor:

1. Select Configure Inline Suggestions... from the Chat menu in the VS Code title bar.

1. Select Change Completions Model..., and then select one of the models from the list.

> [!NOTE]
> The list of available models might vary and change over time. When no alternative models are available, the option to change the model is not available.
>
> If you are a Copilot Business or Enterprise user, your Administrator needs to enable certain models for your organization by opting in to Editor Preview Features in the [Copilot policy settings](https://docs.github.com/en/enterprise-cloud@latest/copilot/managing-copilot/managing-github-copilot-in-your-organization/managing-policies-for-copilot-in-your-organization#enabling-copilot-features-in-your-organization) on GitHub.com.
