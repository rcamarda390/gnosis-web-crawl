---
title: "Set up GitHub Copilot in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/copilot.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Set up GitHub Copilot in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot-2.md
---

# Set up GitHub Copilot in VS Code

> Source: https://code.visualstudio.com/docs/setup/copilot.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up GitHub Copilot in VS Code.

Use this guide to sign in to GitHub Copilot in Visual Studio Code and manage your account. If you already have Copilot access, sign in with that GitHub account.

To use another provider's account or your own API key, see other AI access options.

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Choose your first AI task">
Start with your own code or a guided sample project.

* [Explore your code without changing files](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md)
* [Build a sample app](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md)

</div>

## Before you start

Review these account, usage, and data-handling details before you send project content to an AI model:

* Account access: the recommended setup uses a GitHub account with a Copilot plan. If your employer provides Copilot, use the account and policies for your organization. Without a plan, signing in enrolls an eligible account in Copilot Free.
* Usage and billing: models accessed through Copilot consume AI credits from your Copilot plan. Learn about [AI credits and model costs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md).
* Monitor usage: open the Copilot status dashboard from the VS Code Status Bar to view the percentage of your monthly allowance that you used. Learn [how to monitor usage and what happens when you reach a limit](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md).
* Data handling: review the [GitHub Copilot Trust Center](https://resources.github.com/copilot-trust-center/) and your organization's policies before you send work code. VS Code [telemetry settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-telemetry.md) are separate from AI-provider data handling.

## Set up GitHub Copilot

Follow these steps to get started with Copilot in VS Code:

1. Hover over the Copilot icon in the Status Bar and select Use AI Features.

1. Choose a sign-in method and follow the prompts.

    * If you already have a Copilot subscription for your account, VS Code will use that subscription.

    * If you don't have a Copilot subscription yet, you'll be signed up for the [Copilot Free plan](https://github.com/github-copilot/signup) and get a monthly allowance of inline suggestions and AI credits. Learn more about the different [GitHub Copilot plans](https://docs.github.com/en/copilot/get-started/plans).

1. Choose a first task:

    * Use your own project: [explore a codebase without changing files](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md) and check the explanation against your code.

    * Use a practice project: [build and validate a small app](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md) with recommended defaults.

> [!IMPORTANT]
> Telemetry in your free version of GitHub Copilot is currently enabled. By default, code suggestions that match public code, including code references in the VS Code and [github.com](https://github.com/copilot) experience, are allowed. You can opt out of telemetry data collection by disabling telemetry in VS Code by setting setting(telemetry.telemetryLevel) to off, or you can adjust both telemetry and code suggestion settings in [Copilot Settings](https://github.com/settings/copilot).

## Use Copilot with a GHE account

If your Copilot subscription is associated with a GitHub Enterprise (GHE) account, you can sign in to Copilot in VS Code with your GHE credentials.

1. If you haven't already, hover over the Copilot icon in the Status Bar and select Use AI Features.

1. In the sign in dialog, choose Continue with GHE.com and provide your GHE instance URL and credentials.

If you need to switch between a GitHub.com account and a GHE account, see Use a different GitHub account per workspace or profile for instructions.
