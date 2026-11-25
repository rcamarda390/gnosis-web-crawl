---
title: "Manage AI settings in enterprise environments: Control the Agent option and Agents window"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments: Control the Agent option and Agents window."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-9.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments: Control the Agent option and Agents window.

## Control the Agent option and Agents window

The ChatAgentMode policy controls setting(chat.agent.enabled). It is not a blanket restriction on [agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

Set it to false to disable the Agent option in the agents dropdown and make the Agents window unavailable. When agent mode is disabled by policy, the built-in Ask and deprecated Edit modes remain available.

The policy does not remove Agent Host harnesses, such as Copilot, from the [Session Target UI control](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) in the editor. Developers can still start agent sessions for those harnesses. Test the available harnesses as well as the dropdown before relying on this policy for your rollout.

## Enable or disable extension language tools

Use the following policies to control extension, browser, and plugin tools:

* Set ChatAgentExtensionTools to false to disable tools contributed by extensions.
* Set BrowserChatTools to false to disable browser tools.
* Set ChatPluginsEnabled to false to disable agent plugin integration.

## Configure Copilot code review

Use CopilotReviewSelection to control code review for selected code. Use CopilotReviewAgent to control access to the code review agent for pull requests and changed files.

## Configure next edit suggestions

Set CopilotNextEditSuggestions to false to disable next edit suggestions.

## Enable or disable Claude Agent

Set Claude3PIntegration to false to disable Claude Agent sessions in VS Code.

Setting this policy to true does not grant an exception to the default Claude and Codex restriction under enterprise-managed settings.

## Enable or disable the copilot command

VS Code includes a copilot command that runs GitHub Copilot CLI. When Copilot CLI isn't installed, the command offers to install it from GitHub. On Windows, setup can also [add the command to PATH and install Copilot CLI](by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows.md).

Set the CopilotCliCommand policy to false to turn off the command. This policy controls setting(chat.copilotCliCommand.enabled). When the policy is disabled:

* New integrated terminals don't include the copilot command.
* On Windows, setup doesn't show its GitHub Copilot CLI page or install Copilot CLI. The next time setup runs, for example during an update, it removes the copilot command from PATH. Until then, the command doesn't install Copilot CLI.

The policy doesn't affect a Copilot CLI installation that you deploy separately. To control which Copilot CLI version developers use and where it comes from, disable the policy and deploy Copilot CLI with your own software distribution tools. Learn more about [installing GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli).

Whether developers can use Copilot CLI is controlled by your GitHub organization and enterprise settings, which Copilot CLI applies after sign-in.
