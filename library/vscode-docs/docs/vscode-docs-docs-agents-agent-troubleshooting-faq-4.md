---
title: "GitHub Copilot frequently asked questions: Agents are not available in chat"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use GitHub Copilot frequently asked questions: Agents are not available in chat."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq-5.md
---

# GitHub Copilot frequently asked questions

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitHub Copilot frequently asked questions: Agents are not available in chat.

## Agents are not available in chat

Verify that agents are turned on with the setting(chat.agent.enabled) setting. Your organization can manage this setting with a policy. If the setting is unavailable or managed, contact your administrator.

## What can agents do in VS Code?

Agents handle complete coding tasks autonomously. They plan multi-step implementations, execute coordinated changes across multiple files, run terminal commands, invoke tools, and self-correct when they encounter errors. Use agents for feature implementation, architecture-level refactoring, framework migrations, debugging, and test generation. Learn more about [using agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

## Does Copilot work with large codebases and monorepos?

Yes. VS Code automatically indexes your workspace using semantic search, language intelligence (LSP), and GitHub's code search to provide deep understanding across your repository. For large repositories, [remote indexing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md) uses GitHub's index for fast, comprehensive results across related repositories. Use [multi-root workspaces](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md) to scope context in monorepos, and [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) to describe your project's architecture. See [best practices for large codebases](by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md).

## Can my organization control AI features and agent access?

Yes. Organization administrators can manage Copilot through [enterprise AI settings](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) and [policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md), including enabling or disabling agents, controlling model access, configuring content exclusions, and enforcing trust boundaries. See the [GitHub Copilot Trust Center](https://resources.github.com/copilot-trust-center/) for compliance details.

## Are agents usage-limited?

Agents consume AI credits from your Copilot plan. Paid plans include a monthly AI credits allowance, and you can set a budget for additional usage if needed. You can run multiple agent sessions in parallel. Users on the free plan have a monthly AI credits allowance. Learn more about [usage-based billing](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals) and [GitHub Copilot plans](https://docs.github.com/en/copilot/get-started/plans).

## Not all models are available in the language model picker

You can choose which models are available in the language model picker. Learn how to [customize the language model picker](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

Organizations can restrict access to certain models. If you believe a model should be available, contact your organization administrator.

## How do I prevent the Chat view from opening automatically?

By default, the Chat view opens in the Secondary Side Bar. When you close the Chat view for a workspace, VS Code remembers this setting and does not open the Chat view automatically the next time you open that workspace.

You can change the default visibility directly from the Chat view:

1. Open the Chat view (kb(workbench.action.chat.open)).
1. Select the ... icon in the top-right corner of the Chat view.
1. Select Show View by Default to enable or disable the automatic opening of the Chat view.

You can also control the default visibility of the Secondary Side Bar with the setting(workbench.secondarySideBar.defaultVisibility) setting. Set it to hidden to prevent the Chat view from opening automatically.

## Can I continue a Copilot CLI or Copilot app session in VS Code?

Yes. The External filter defaults to Last 7 Days and shows [supported sessions from other applications on your machine](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) in the Chat view or Agents window. Open a session and send a message to continue it. After you send a message in VS Code, the session is no longer external, so the External filter no longer controls whether it appears.
