---
title: "Choose an agent harness: Local"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Choose an agent harness: Local."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses-6.md
---

# Choose an agent harness

> Source: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Choose an agent harness: Local.

## Local

feature(local-harness)

The Local harness will be removed in February 2027. Use the Copilot harness for new workflows and [move existing workflows to Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md) before then.

Local harness sessions use the models configured in VS Code. [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) to use Copilot-provided models, or [configure your own model credentials](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) for a supported model.

Select Local feature(local-harness) in the Chat view and keep the editor window open while the agent works. Local harness sessions use different [customization settings](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) from Copilot harness sessions.

SDK Policy Hooks are not loaded in Local harness feature(local-harness) sessions. Check [hook compatibility](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) before reusing hooks from another harness.

{% /tab %}
{% /tabs %}

<a name="cloud"></a>

## Cloud target

Use a cloud session to work interactively with an agent on managed compute and return to the same session later, without keeping your own machine online. Cloud is an execution target, separate from your choice of language model.

<a name="cloud-sessions-experimental"></a>

#### Cloud sessions

feature(cloud-sessions)

With setting(chat.agentHost.cloudSandbox.enabled) on, new Cloud sessions use a managed environment running the Copilot runtime. In the Agents window, this replaces the Copilot cloud agent workflow on GitHub Actions for new Cloud sessions. You can send follow-ups and reconnect to the session without keeping your own machine online. Connections require setting(chat.remoteAgentHostsEnabled) and service access for your account.

The cloud environment has its own workspace and tools. Choosing another model doesn't change the harness. Enabling cloud sessions doesn't move a local conversation or local files into the cloud.

To get started, follow [Run cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) for creation, continuation, and lifecycle guidance. The Cloud creation experience depends on your settings and account availability.

## Continue with a different harness

A handoff continues an ongoing task with a different harness or execution environment and carries the conversation history and context with it. The tools, permissions, and models might change because the new configuration provides different capabilities.

### Hand off from a Local harness session

feature(local-harness)

From a Local harness session, you can select another supported harness after work starts. Sessions that use the Copilot or Claude harness, and sessions that use the experimental Codex integration, can receive these handoffs but can't hand off to another harness or to a cloud session.

To hand off a Local harness session:

1. Open the session.

1. In the chat input, open the Session Target dropdown.

1. Select Copilot, Claude, or Codex to continue the work.

VS Code carries the conversation history and context to the destination session. To implement a plan or continue it with another supported session, see [planning with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md).

> [!NOTE]
> When [runtime policy requires the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), opening an unarchived Local harness conversation can move it automatically. Where the host supports conversation import, this preserves history and unsent input without submitting a prompt and archives the original as read-only. If import isn't available, Continue in Copilot attaches the transcript as context to a new conversation and keeps the original available. This differs from a user-initiated handoff. See [transition and history guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md).

Changing a harness is different from starting another conversation or opening the same session in another interface. Learn more about [sessions, forks, and handoffs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-sessions.md).
