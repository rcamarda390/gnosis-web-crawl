---
title: "GitLab Duo Agentic Chat: Select an agent"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Agentic Chat: Select an agent."
relates_to: ["gitlab-user-gitlab-duo-chat-agentic-chat", "gitlab-user-gitlab-duo-chat-agentic-chat-6", "gitlab-user-gitlab-duo-chat-agentic-chat-8"]
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Agentic Chat: Select an agent.

## Select an agent

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/562708) in GitLab 18.4.
- [Added](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/merge_requests/2196) to VS Code and JetBrains IDEs in GitLab 18.5.

{{< /history >}}

When you use Chat in a project in the GitLab UI, VS Code, or a JetBrains IDE,
you can select a specific agent for Chat to use.

Prerequisites:

- In your project, [an agent from the AI Catalog must be enabled](../duo_agent_platform/agents/custom.md#enable-an-agent).
- You must be a member of the project the agent is enabled in.
- For VS Code, [install and configure the GitLab for VS Code extension](../../editor_extensions/visual_studio_code/setup.md) version 6.49.12 or later.
- For a JetBrains IDE, [install and configure the GitLab Duo plugin for JetBrains IDEs](../../editor_extensions/jetbrains_ide/setup.md) version 3.22.0 or later.

To select an agent:

1. In the GitLab UI or your IDE, open a new conversation in GitLab Duo Chat.
1. In the GitLab UI, under the Chat text box, ensure the **Agentic** toggle is turned on.
1. In the dropdown list, select an agent. If you have not set up any
   agents, there is no dropdown list, and Chat uses the default GitLab Duo agent.
1. Enter your question and press <kbd>Enter</kbd> or select **Send**.

After you create a conversation with an agent:

- The conversation remembers the agent you selected. You cannot select a different
  agent for that conversation.
- If you use the chat history to go back to the same conversation, it uses the same agent.
- If you go back to a conversation and the associated agent is no longer available,
  you cannot continue that conversation.

## Prompt caching

{{< history >}}

- Introduced in GitLab 18.7.

{{< /history >}}

Prompt caching is enabled by default, and only works when the selected Agentic
Chat model is from Anthropic or is an Anthropic model served through Vertex.

When prompt caching is enabled, chat prompt data is temporarily stored in memory
by the model vendor.

Prompt caching significantly improves latency by avoiding the
re-processing of cached prompt and input data.

You can [turn off prompt caching](../gitlab_duo/data_usage.md#turn-off-prompt-caching):

- On GitLab.com: For a top-level group.
- On GitLab Self-Managed: For an instance.

This setting applies to all GitLab Duo Agent Platform features.
