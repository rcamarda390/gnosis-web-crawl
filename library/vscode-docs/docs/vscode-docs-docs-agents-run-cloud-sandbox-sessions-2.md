---
title: "Run agent sessions in the cloud: Cloud workspace"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/cloud-sandbox-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run agent sessions in the cloud: Cloud workspace."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md
---

# Run agent sessions in the cloud

> Source: https://code.visualstudio.com/docs/agents/run/cloud-sandbox-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run agent sessions in the cloud: Cloud workspace.

## Cloud workspace

The selected repository is prepared in the cloud environment. Files, dependencies, terminal state, and uncommitted changes on your local machine aren't automatically copied there. Give the agent the context it needs in the prompt, and use the capabilities available in the cloud session rather than assuming local extension tools are present.

> [!NOTE]
> The setting(chat.agentHost.cloudSandbox.earlyPreparation) setting can prepare cloud compute while you compose a prompt, before you send it. It is off by default.

## Continue an existing cloud session

To pick up the same task, open its existing session rather than create another Cloud session:

1. Sign in to VS Code with the account that owns the cloud session.

1. Find the session in the [sessions list](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md). Check the repository and list filters if it isn't visible.

1. Open the session and check its connection state before sending a follow-up.

1. Once connected, send your next instruction in the same conversation.

In the Agents window, opening or restoring a cloud chat connects to or wakes its environment. To wait until you start composing or explicitly connect, turn off setting(chat.agentHost.cloudSandbox.autoConnectOnOpen).

In the Chat view, opening an existing cloud session connects to its environment if it is already online, but doesn't automatically wake an offline environment.

A recorded transcript can be available even when the environment isn't connected. Reading history is different from resuming live work. If the session is read-only, check whether the environment is still available and connect before trying to send a message.

Cloud execution doesn't depend on your local application remaining open, but the service controls environment availability and lifetime. Don't treat a cloud environment as permanent storage or assume that a transcript guarantees a running environment.

## Review work and finish a session

Review the agent's changes and verification results in the connected session before you integrate them. Ask for the relevant tests and inspect what actually ran in the cloud environment. Use the repository's branch and pull request workflow when you want to share the result for review.

These actions have different effects:

| Action | Effect |
|--------|--------|
| Stop the active request | Requests cancellation of the current agent work. It doesn't undo completed edits or external actions. |
| Close the chat or disconnect | Ends your interaction or connection, not the cloud environment's lifetime. |
| Mark the session as done | Organizes the recorded task. It isn't a compute-shutdown control. |
| Delete the session | Deletes the cloud task. This doesn't confirm whether the underlying compute environment was deleted. |

The service manages cloud resources separately from the session list. Preserve work you need in your repository before deleting a task or relying on later environment access.

## Troubleshoot cloud sessions

| Symptom | What to check |
|---------|---------------|
| Cloud session creation is unavailable | Check feature availability, account access, organization restrictions, and setting(chat.remoteAgentHostsEnabled). |
| The repository can't be selected or cloned | Use a GitHub.com repository and an account with access to it. Check the reported repository or authentication error before retrying. |
| An existing session is missing | Use the owning account and check repository grouping and session filters. A deleted task isn't an existing session to resume. |
| A transcript opens but can't accept messages | Check the environment's availability and connection state. History alone doesn't provide a live host. |
| Local tools or files are missing | Cloud execution uses its own workspace and tools. Local editor state and installed extensions aren't automatically available there. |

## Related resources

* [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md)
* [Connect to sessions on your own machines](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md)
* [Secure AI-assisted development](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)
