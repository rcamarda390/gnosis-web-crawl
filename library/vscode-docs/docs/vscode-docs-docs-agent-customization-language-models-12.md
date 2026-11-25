---
title: "AI language models in VS Code: Change the model for inline suggestions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: Change the model for inline suggestions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-11.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-13.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: Change the model for inline suggestions.

## Change the model for inline suggestions

To change the language model that is used for generating inline suggestions in the editor:

1. Select Configure Inline Suggestions... from the Chat menu in the VS Code title bar.

1. Select Change Completions Model..., and then select one of the models from the list.

> [!NOTE]
> The list of available models might vary and change over time. When no alternative models are available, the option to change the model is not available.
>
> If you are a Copilot Business or Enterprise user, your Administrator needs to enable certain models for your organization by opting in to Editor Preview Features in the [Copilot policy settings](https://docs.github.com/en/enterprise-cloud@latest/copilot/managing-copilot/managing-github-copilot-in-your-organization/managing-policies-for-copilot-in-your-organization#enabling-copilot-features-in-your-organization) on GitHub.com.

## Change the model for Voice Mode

To use an OpenAI Live model for spoken agent conversations, [configure Voice Mode with your own OpenAI key](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md). feature(voice-mode) The voice model handles the spoken conversation separately from the model selected for coding tasks in chat.

## Change the model for utility tasks

In addition to the main chat model, VS Code uses lightweight models in the background for utility tasks such as generating titles, creating commit messages and pull request descriptions, and detecting intent. The model you select for a chat or agent session does not control these utility tasks. By default, these tasks use built-in utility models provided by GitHub Copilot. You can override which model is used for these tasks with any available model, including BYOK and extension-provided models.

There are two settings for utility models, depending on the type of task:

* setting(chat.utilityModel): Override the model used for general utility flows, such as generating titles and summaries, settings search, and Git review.
* setting(chat.utilitySmallModel): Override the model used for fast, lightweight utility flows, such as commit messages, pull request titles and descriptions, rename suggestions, branch name generation, prompt categorization, and intent detection. A fast and inexpensive model is recommended for this setting.

Both settings default to Default, which uses the built-in utility model from GitHub Copilot.

If you use BYOK models without signing into a GitHub account, the built-in utility models are not available. VS Code shows a notification in the Chat view that prompts you to configure utility models. Set setting(chat.utilityModel) and setting(chat.utilitySmallModel) to a BYOK model to enable utility features like title generation, commit message creation, and pull request description creation.

#### Configure the default utility model for BYOK models

When you select a BYOK model as the main agent model, use the setting(chat.byokUtilityModelDefault) setting to control which model built-in utility flows use by default. This setting accepts the following values:

## Change the model for utility tasks (cont. 1)

* None: Do not use a default utility model.
* Main Agent Model: Use the selected BYOK main agent model for utility flows.
* GitHub Copilot: Use the default GitHub Copilot utility models.

> [!NOTE]
> By default, utility flows use GitHub Copilot utility models when a Copilot token is available. If no Copilot token is available, configure setting(chat.utilityModel) and setting(chat.utilitySmallModel), or select Main Agent Model, to enable utility features.

This setting has no effect when the main agent model is provided by GitHub Copilot. A specific model configured in setting(chat.utilityModel) or setting(chat.utilitySmallModel) takes precedence over this default.
