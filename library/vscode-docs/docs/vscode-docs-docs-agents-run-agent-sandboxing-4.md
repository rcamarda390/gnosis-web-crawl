---
title: "Sandbox Copilot agent sessions: Configure persistent path permissions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Sandbox Copilot agent sessions: Configure persistent path permissions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-5.md
---

# Sandbox Copilot agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sandbox Copilot agent sessions: Configure persistent path permissions.

## Configure persistent path permissions

To configure paths directly, use setting(chat.agent.sandbox.fileSystem.userConfiguredPaths) in the [Settings editor](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). Its three lists default to empty:

| Property | Permission |
|---|---|
| readwritePaths | Read and change files. |
| readonlyPaths | Read files without changing them. |
| deniedPaths | No access. |

For example, allow writing build output, reading shared source, and no access to a sensitive folder. Replace the placeholders with absolute paths on the machine where commands run:

```json
{
    "chat.agent.sandbox.fileSystem.userConfiguredPaths": {
        "readwritePaths": ["<absolute-path-to-build-output>"],
        "readonlyPaths": ["<absolute-path-to-shared-source>"],
        "deniedPaths": ["<absolute-path-to-sensitive-data>"]
    }
}
```

In JSON, escape Windows backslashes, such as C:\\projects\\build-output. If a path appears in more than one list, denied access takes precedence over read-only access, which takes precedence over read and write access.

The working directory and runtime defaults also contribute to the effective policy. Common developer-tool locations can be accessible even when these lists are empty. To restrict that access, see developer-tool access. Verify the combined restrictions with /sandbox policy.

## Read attached files and folders

Files and folders you explicitly [attach to a message](by-subject/vscode-docs/docs/vscode-docs-docs-chat-copilot-chat-context.md) can receive read access for the sandboxed session without changing settings. In Manual permissions, reading those attachments doesn't require another outside-workspace read approval. This doesn't permit edits.

Attachments don't override denied paths or an organization's explicit read-only path list. A folder attachment doesn't include symlink targets outside that folder. Attaching a parent of the workspace or another writable folder doesn't grant read access to that whole parent. Attach specific files instead.

## Configure network access

By default, outbound network access is allowed and local-network access is off. Choose the access the task needs:

| Your task | Configuration |
|---|---|
| Keep outbound access available. | Leave setting(chat.agent.sandbox.network.allowNetwork) at true. Domain restrictions still apply. |
| Block outbound access. | Set setting(chat.agent.sandbox.network.allowNetwork) to false. This also blocks outbound access for the integrated browser in the sandboxed session. |
| Limit network destinations. | Keep outbound access on and configure setting(chat.agent.sandbox.network.allowedDomains) and setting(chat.agent.sandbox.network.deniedDomains). |
| Reach a service on the execution machine or private network. | Turn on setting(chat.agent.sandbox.network.allowLocalNetwork) only if the task needs that access. |

A nonempty allowed-domain list limits destinations to matching entries. Denied domains take precedence. Both lists support patterns such as *.example.com. In a sandboxed session, an empty allowed-domain list adds no restriction. To block outbound access, set setting(chat.agent.sandbox.network.allowNetwork) to false.

For example, this configuration allows outbound connections to api.github.com rather than arbitrary sites:

```json
{
    "chat.agent.sandbox.network.allowNetwork": true,
    "chat.agent.sandbox.network.allowedDomains": [
        "api.github.com"
    ]
}
```

Add other destinations only when the task needs them. These domain restrictions also apply to the integrated browser in sandboxed Copilot sessions. Restart VS Code after changing domain settings so new integrated browser sessions use the updated policy.

On Windows, using a proxy, domain restrictions, or credential masking requires setting(chat.agent.sandbox.network.allowLocalNetwork) to be true. Sandboxed processes use it to reach a local proxy listener. Without it, commands that need the proxy can't launch. Turning it on also permits additional access to the local network.
