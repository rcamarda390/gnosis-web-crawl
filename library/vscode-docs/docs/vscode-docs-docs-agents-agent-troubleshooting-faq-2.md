---
title: "GitHub Copilot frequently asked questions: How can I monitor my Copilot usage?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use GitHub Copilot frequently asked questions: How can I monitor my Copilot usage?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq-3.md
---

# GitHub Copilot frequently asked questions

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitHub Copilot frequently asked questions: How can I monitor my Copilot usage?.

## How can I monitor my Copilot usage?

You can view the current Copilot usage in the Copilot status dashboard, available through the VS Code Status Bar. The dashboard shows the following information:

* Inline suggestions: The percentage of inline suggestions quota you have used in the current month. Paid plans have an unlimited quota for inline suggestions.
* AI credits: The percentage of your monthly AI credits allowance you have used in the current month.

Visit the GitHub Copilot documentation for more information about [monitoring usage and entitlements](https://docs.github.com/en/copilot/managing-copilot/monitoring-usage-and-entitlements/monitoring-your-copilot-usage-and-entitlements). For tips on reducing credit consumption, see [optimize AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md).

## I reached my inline suggestions or AI credits limit

Your inline suggestions allowance and AI credits allowance reset every month. If you've only reached the AI credits limit, you can still use inline suggestions. Similarly, if you've reached the limit for inline suggestions, you can still use chat.

For users on Copilot Free, to access more inline suggestions and AI credits, you can sign up for a [paid plan](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals) directly from VS Code. Alternatively, you can wait until the next month to continue using Copilot for free.

If you're on a paid plan and exhaust your AI credits, you can set a budget for additional usage and keep working, or wait until the next monthly cycle when your allowance resets. Learn more about [what happens if you exceed your included AI credits](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals#what-happens-if-i-exceed-my-included-ai-credits) in the GitHub Copilot documentation.

For tips on reducing credit consumption, see [optimize AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md).

## My Copilot subscription is not detected in VS Code

To use your Copilot plan in chat, you must be signed into Visual Studio Code with the GitHub account that has access to the plan.

* If your Copilot subscription is associated with another GitHub account, sign out of your GitHub account and sign in with another account. Use the Accounts menu in the Activity Bar for signing out of your current GitHub account. See [Use a different GitHub account with Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) for more information.

* Verify that your Copilot subscription is still active in [GitHub Copilot settings](https://github.com/settings/copilot).

* If you're using a Copilot plan for a managed user account on GHE.com, you need to update some settings before you sign in. See [Using GitHub Copilot with an account on GHE.com](https://docs.github.com/en/copilot/managing-copilot/configure-personal-settings/using-github-copilot-with-an-account-on-ghecom).

## How can I switch accounts for Copilot?

If your Copilot subscription is associated with another GitHub account, sign out of your GitHub account in VS Code, and sign in with another account.

See [Use a different GitHub account with Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) for more information.

## How can I remove Copilot from VS Code?

You can disable the built-in AI features in VS Code with the setting(chat.disableAIFeatures) setting, similar to how you configure other features in VS Code. This disables and hides features like chat or inline suggestions in VS Code and disables the Copilot extensions. You can configure the setting at the workspace or user level.

Alternatively, use the Learn How to Hide AI Features action from the Chat menu in the title bar to access the setting.

> [!NOTE]
> If you have previously disabled the built-in AI features, your choice is respected upon updating to a new version of VS Code.
