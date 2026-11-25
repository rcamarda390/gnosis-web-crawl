---
title: "Set up GitHub Copilot in VS Code: Other AI access options"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/copilot.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Set up GitHub Copilot in VS Code: Other AI access options."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot-3.md
---

# Set up GitHub Copilot in VS Code

> Source: https://code.visualstudio.com/docs/setup/copilot.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up GitHub Copilot in VS Code: Other AI access options.

## Other AI access options

To use another provider's account, follow the [Anthropic Claude setup](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) or [OpenAI Codex setup](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). To connect a model with your own API key, follow the [bring your own key (BYOK) setup](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md). These routes have their own requirements. Some agent workflows without GitHub sign-in are experimental.

Access through another provider's credentials follows that provider's usage, billing, and data-handling terms. Compare [harness authentication and billing options](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

BYOK can provide chat access without a Copilot plan, but it doesn't replace the GitHub Copilot service for inline suggestions, semantic search, or embeddings.

> [!NOTE]
> Claude and Codex harnesses are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), even with separate provider credentials. Contact the IT team that deployed the settings to discuss access.

## Use a different GitHub account with Copilot

If your Copilot subscription is associated with another GitHub account, follow these steps to sign out of your GitHub account in VS Code, and sign in with another account.

1. Select the Accounts menu in the Activity Bar, and then select Sign out for the account you're currently signed in with.

Accounts menu in VS Code, showing the option to sign out of the current GitHub account.

1. Sign in to your GitHub account using any of the following methods:

    * Select Sign in to use Copilot from the Copilot menu in the Status Bar.

Sign in to use Copilot from the Copilot status menu.

    * Select the Accounts menu in the Activity Bar, and then select Sign in with GitHub to use GitHub Copilot.

Accounts menu in VS Code, showing the option to sign in with GitHub to use GitHub Copilot.

    * Run the GitHub Copilot: Sign in command in the Command Palette (kb(workbench.action.showCommands)).

## Use a different GitHub account per workspace or profile

You can use different GitHub accounts for Copilot per VS Code workspace or profile. This is useful if you use Copilot with different accounts for work and personal projects, or if you want to use different accounts for different extensions that use GitHub authentication.

Follow these steps to configure which GitHub account to use for Copilot. This configuration is saved per workspace and per profile.

* For GitHub.com accounts:

    1. In the Accounts menu in the Activity Bar, select Manage Extension Account Preferences
    1. Select GitHub Copilot Chat from the list of extensions
    1. Choose the GitHub account you want to use for Copilot in the current workspace and profile

* For GHE.com accounts:

    > [!TIP]
    > If you only want to use a GHE account for Copilot, follow the steps in Use Copilot with a GHE account to sign in with your GHE account.

    1. Run Preferences: Open User Settings (JSON) or Preferences: Open Workspace Settings (JSON) from the Command Palette (kb(workbench.action.showCommands))

    1. Add the following setting to specify GitHub Enterprise as the authentication provider for Copilot:

        ```json
        "github.copilot.advanced": {
            "authProvider": "github-enterprise"
        }
        ```

    1. Re-sign in to your GitHub Enterprise account if you're not already signed in

## Remove AI features from VS Code

You can disable the built-in AI features in VS Code with the setting(chat.disableAIFeatures) setting, similar to how you configure other features in VS Code.

This setting disables and hides features like chat or inline suggestions in VS Code and disables the Copilot extension. You can configure the setting at the workspace or user level.
