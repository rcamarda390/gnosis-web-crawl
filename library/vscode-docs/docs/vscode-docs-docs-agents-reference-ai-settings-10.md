---
title: "AI settings reference: Sandboxing and network access (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Sandboxing and network access (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-11.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Sandboxing and network access (cont. 2).

## Sandboxing and network access (cont. 2)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.agent.networkFilter)<br/>Apply domain filtering to supported editor fetch and integrated browser tools using setting(chat.agent.sandbox.network.allowedDomains) and setting(chat.agent.sandbox.network.deniedDomains). Turning this off doesn't remove restrictions from an enabled Copilot sandbox. Restart after changes so new integrated browser sessions use the updated policy. | false |
| setting(chat.agent.sandbox.network.allowedDomains)<br/>Configure [allowed network destinations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md). In sandboxed Copilot sessions, an empty list adds no restriction and a nonempty list limits destinations. It doesn't turn on outbound access. Also used by supported editor tools when setting(chat.agent.networkFilter) is on; outside sandboxing, those tools block all domains when both lists are empty. Supports *.example.com. Restart after changes so new integrated browser sessions use the updated policy. | [] |
| setting(chat.agent.sandbox.network.deniedDomains)<br/>Configure [blocked network destinations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) for sandboxing and supported editor tools using setting(chat.agent.networkFilter). Denied domains take precedence over allowed domains. Supports *.example.com. Restart after changes so new integrated browser sessions use the updated policy. | [] |

<a name="legacy-local-and-custom-terminal-sandbox-settings"></a>

<a name="local-and-custom-terminal-sandbox-settings"></a>

#### Local harness and custom terminal sandbox settings

The following settings configure the Local harness sandbox feature(local-harness) or custom terminal behavior. They do not configure sandboxing for the Copilot harness's default tools.

## Sandboxing and network access (cont. 3)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.agent.sandbox.allowNetwork) _(Deprecated)_<br/>Former network access setting. Its value migrates to setting(chat.agent.sandbox.network.allowNetwork). | true |
| setting(chat.agent.sandbox.retryWithAllowNetworkRequests) _(Preview, deprecated, Local harness only)_<br/>Allow a blocked terminal command in a Local harness session to retry inside the sandbox with unrestricted network access after user confirmation. | true |
| setting(chat.agent.sandbox.fileSystem.linux) _(Preview, deprecated)_<br/>Configure Local harness sandbox file system access on Linux with allowRead, allowWrite, denyRead, and denyWrite. | {} |
| setting(chat.agent.sandbox.fileSystem.mac) _(Preview, deprecated)_<br/>Configure Local harness sandbox file system access on macOS with allowRead, allowWrite, denyRead, and denyWrite. | {} |
