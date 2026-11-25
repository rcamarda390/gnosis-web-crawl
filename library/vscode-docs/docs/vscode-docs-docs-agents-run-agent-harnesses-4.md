---
title: "Choose an agent harness: Claude"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Choose an agent harness: Claude."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses-5.md
---

# Choose an agent harness

> Source: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Choose an agent harness: Claude.

## Claude

Claude support is enabled by default unless [enterprise-managed settings disable the harness](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md). When organization policy permits it, turn support on or off with setting(chat.agentHost.claudeAgent.enabled) (Experimental).

To use Claude, configure one of these authentication and billing options:

* GitHub Copilot subscription: sign in to GitHub to use Copilot-routed models. Usage is billed through your Copilot subscription.
* Bring your own key (BYOK): use a Claude API key or another supported Claude BYOK option. Usage is billed by your configured provider.

When both options are available, the model picker groups models by Anthropic and Copilot. The model you select determines the provider and billing method for the next turn. You can switch between BYOK-backed and Copilot-routed models in an existing Claude harness session.

<a id="use-claude-without-github-sign-in" name="use-claude-without-github-sign-in"></a>

To use Claude without signing in to GitHub _(Experimental)_, configure a Claude API key or another supported Claude BYOK option. For an Anthropic API key, set ANTHROPIC_API_KEY in your environment or in the env object in ~/.claude/settings.json. Learn more about [Claude Code authentication](https://code.claude.com/docs/en/authentication).

With your BYOK credentials configured, open the Agents window while signed out of GitHub. The model picker only shows models from your Claude BYOK configuration until you sign in. After you sign in to GitHub, Copilot-routed models are also available.

See [Claude permission modes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) for approval behavior and related cautions.

{% /tab %}
{% tab label="Codex" %}

## Codex

Codex is not listed by default. Choose one of the following integrations. You don't need both.

#### Extension-based integration

To use Codex in the Chat view, install and enable the [OpenAI Codex extension](https://marketplace.visualstudio.com/items?itemName=openai.chatgpt). Follow the extension's documentation for authentication and permissions.

#### Agent Host integration (Experimental)

> [!NOTE]
> The Codex Agent Host integration is disabled when [enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits it. A ChatGPT account or the integration's user setting set to true doesn't override that restriction. Contact the IT team that deployed the settings to discuss access.

Enable setting(chat.agentHost.codexAgent.enabled) to make Codex available in the Agents window without the OpenAI Codex extension.

To also use this integration in the Chat view, enable setting(chat.editor.codex.preferAgentHost) and restart VS Code when prompted. Only one Codex implementation appears in each window. In the Session Target UI control, this setting replaces the Codex choice contributed by the OpenAI extension.

Choose one of these access options for the Agent Host integration:

* GitHub Copilot subscription: sign in to GitHub to use Copilot-backed models. This option requires Copilot Pro+.
* ChatGPT account: open the account menu and select Sign in to ChatGPT. A free ChatGPT account is sufficient.

When both accounts are signed in, the model picker groups models by Copilot and ChatGPT. Your selection determines which account provides model access, and VS Code saves that provider with the session.

## Codex (cont. 1)

To use Codex without signing in to GitHub _(Experimental)_, configure the Agent Host integration and sign in to ChatGPT as described above. The Agents window then shows ChatGPT-backed models while signed out of GitHub. Copilot-backed models prompt you to sign in to GitHub, and the browser-based Agents window still requires GitHub sign-in.

See [Codex approval presets](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) for approval behavior and related cautions.

{% /tab %}
{% tab label="Local" %}
