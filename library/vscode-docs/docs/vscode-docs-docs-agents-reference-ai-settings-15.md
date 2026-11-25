---
title: "AI settings reference: Agent Host"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Agent Host."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-14.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-16.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Agent Host.

## Agent Host

| Setting and Description | Default |
|------------------------|---------------|
| setting(sessions.keepAwakeWhileWorking)<br/>Control when each Agent Host prevents idle sleep on its machine while a chat is working. This machine-scoped setting applies to the host, not a connecting client. whenPluggedIn prevents idle sleep when the host reports external power, always also prevents it on battery, and never allows idle sleep. Linux desktop cannot detect external power, so whenPluggedIn allows idle sleep there. The hold ends two minutes after the last running chat stops. The display can turn off, and explicit sleep isn't inhibited. | "whenPluggedIn" |
| setting(chat.agentHost.byokModels.enabled) feature(agent-host-byok-models)<br/>Make extension-provided [BYOK](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) models available to the Agent Host. Changes are synchronized to the running process. | false |
| setting(chat.copilot.memory.enabled)<br/>Use [Copilot Memory](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md) in local Copilot sessions. Cloud storage is the default, with GitHub account settings and organization policies applied. Changes apply to sessions created or resumed after the setting changes. | true |
| setting(chat.copilot.memory.local.enabled) _(Experimental)_<br/>Store repository memories in [.github/copilot-memories.jsonl](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md) instead of the cloud. Requires chat.copilot.memory.enabled and a GitHub-hosted repository. User-scoped memories aren't supported. Cloud-memory policies don't apply, and the file can be committed. Changing this setting restarts the runtime after active turns finish. | false |

## Agent Host (cont. 1)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.agentHost.claudeAgent.enabled) _(Experimental)_<br/>Make the Claude provider available to the [Agent Host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md), unless [enterprise-managed settings disable it](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md). Restart the Agent Host process for the change to take effect. | true |
| setting(chat.agentHost.codexAgent.enabled) _(Experimental)_<br/>Make the Codex provider available to the [Agent Host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md), unless [enterprise-managed settings disable it](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md). Enabling takes effect without a restart. Disabling takes effect after the next Agent Host restart. | false |
| setting(chat.agentHost.computerUse.enabled) feature(computer-use)<br/>Offer [computer use](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) in local Copilot sessions on macOS and Windows to interact with desktop applications. The plugin downloads on first use and requires activation and application approvals. Restart VS Code after changing this setting. | false |
| setting(chat.copilot.localModel.enabled) feature(on-device-models)<br/>Offer [on-device models](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) to download and run on this device with llama.cpp. Changes restart the local Copilot runtime after active turns finish. | false |
| setting(chat.copilot.localModel.useInAuto) feature(on-device-models)<br/>Enable Auto to route turns to the active on-device model, with cloud fallback. Changes take effect immediately. | false |
| setting(chat.copilot.localModel.llamaServerPath) feature(on-device-models)<br/>Specify the absolute path to a user-installed llama-server executable. VS Code doesn't install llama.cpp. | "" |
