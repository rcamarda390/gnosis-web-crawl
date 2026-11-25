---
title: "Choose an agent harness: Identify your current harness"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Choose an agent harness: Identify your current harness."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses-4.md
---

# Choose an agent harness

> Source: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Choose an agent harness: Identify your current harness.

## Identify your current harness

To identify the current harness for a chat session, use one of the following methods:

* In the editor window, the active harness is shown as a prefix in the chat title.

* In the Agents window, the chat input box shows the active harness as the watermark.

* In the Agents window, hover over the session entry in the sessions list to see a tooltip showing the harness.

For a nested chat that uses a different harness from its parent session, hover over its chat tab or its entry in the sessions list to see the chat's harness.

## Requirements and setup

Check the accounts, extensions, and settings needed for your chosen harness or the Cloud target. If a choice does not appear in the Session Target UI control, start with its requirements below.

Your harness and model access are separate choices. Using a provider's model through Copilot is different from using that provider's own credentials. The access option you select determines which account's usage limits and billing apply.

If you're starting with an existing account or key:

* GitHub Copilot access: Start with the Copilot harness. The Anthropic Claude and OpenAI Codex integrations also offer Copilot-routed models, subject to their requirements.
* Anthropic Claude credentials: Follow the authentication options.
* ChatGPT account: Follow the Codex setup for your chosen integration.
* Another model API key or local model: [Configure a model provider](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) for Local sessions or supported Experimental Copilot harness workflows.

For access through a provider's own credentials, that provider's usage limits, billing, and data-handling terms apply. Organization policies can restrict the available routes, even when you have separate credentials.

{% tabs id="harness-setup" %}
{% tab label="Copilot" %}

## Copilot

To use models through GitHub Copilot, follow the [Copilot setup guide](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md). Copilot harness sessions use the same GitHub authentication context as chat in VS Code, including your GitHub Enterprise account when configured.

To use supported models through your own credentials, follow the [Experimental Agent Host BYOK setup](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md). This is separate from configuring provider-native authentication for the Anthropic Claude or OpenAI Codex harness.

For managed user accounts on GHE.com, complete the setup in [Using GitHub Copilot with an account on GHE.com](https://docs.github.com/en/copilot/managing-copilot/configure-personal-settings/using-github-copilot-with-an-account-on-ghecom).

Before reusing a Local harness feature(local-harness) session's configuration, check [tool availability](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) and [MCP configuration compatibility](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md). Copilot harness sessions don't have access to every built-in or extension-provided tool. The shared SDK runtime also does not imply identical tools, models, permissions, or customizations across products, or that all sessions and personal settings synchronize.

For enterprise SDK Policy Hooks requirements, see [enterprise hook configuration](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

To let a local Copilot session interact with desktop applications on macOS or Windows, see [computer use](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) feature(computer-use).

{% /tab %}
{% tab label="Claude" %}
