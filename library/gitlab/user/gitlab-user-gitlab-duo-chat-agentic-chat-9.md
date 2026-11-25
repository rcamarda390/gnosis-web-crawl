---
title: "GitLab Duo Agentic Chat: Select an agent"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agentic Chat: Select an agent."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-8.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-10.md
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agentic Chat: Select an agent.

## Select an agent

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/562708) in GitLab 18.4.
- [Added](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/merge_requests/2196) to VS Code and JetBrains IDEs in GitLab 18.5.

When you use Chat in a project in the GitLab UI, VS Code, or a JetBrains IDE,
you can select a specific agent for Chat to use.

Prerequisites:

- In your project, [an agent from the AI Catalog must be turned on](https://docs.gitlab.com/user/duo_agent_platform/agents/custom.md#turn-on-an-agent).
- You must be a member of the project the agent is turned on in.
- For VS Code, [install and configure the GitLab for VS Code extension](https://docs.gitlab.com/editor_extensions/visual_studio_code/setup.md) version 6.49.12 or later.
- For a JetBrains IDE, [install and configure the GitLab Duo plugin for JetBrains IDEs](https://docs.gitlab.com/editor_extensions/jetbrains_ide/setup.md) version 3.22.0 or later.

To select an agent:

1. In the GitLab UI or your IDE, open a new conversation in GitLab Duo Chat.
1. In the GitLab UI, under the Chat text box, ensure the Agentic toggle is turned on.
1. In the dropdown list, select an agent. If you have not set up any
   agents, there is no dropdown list, and Chat uses the default GitLab Duo agent.
1. Enter your question and press <kbd>Enter</kbd> or select Send.

After you create a conversation with an agent:

- The conversation remembers the agent you selected. You cannot select a different
  agent for that conversation. In the new IDE layout, if you select a different agent,
  Chat asks you to confirm, then starts a new conversation.
- If you use the chat history to go back to the same conversation, it uses the same agent.
- If you go back to a conversation and the associated agent is no longer available,
  you cannot continue that conversation.

## Attach images

- Status: Experiment

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/250665) in GitLab 19.5 as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment) with a [feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named dap_web_chat_file_attachments. Disabled by default.
- Instance setting to allow file attachments [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/269169) in GitLab 19.6.
- Group setting to allow file attachments [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/268362) in GitLab 19.6.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

Attach images to a Chat message in the GitLab UI so Chat can answer questions about them.
For example, you can attach a screenshot of an error message or a UI design.

Chat sends your images and message to the model provider.
Do not attach images that contain sensitive information.

## Supported formats and limits

| Limit | Value |
| ----- | ----- |
| Formats | PNG, JPEG, and WebP |
| Size of each image | 2 MiB |
| Images in each message | 5 |
| Total size of the images in each message | 2.5 MB |

If a file does not meet these limits, Chat does not attach it and shows a message.

These restrictions also apply:

- Chat does not support other file types, like PDF, GIF, and HEIC.
- You can attach images only in the GitLab UI, not in editor extensions.
- Because of the total size limit, a message cannot contain five images of the maximum size.

## Allow file attachments for an instance

- Offering: GitLab Self-Managed, GitLab Dedicated

Allow file attachments for an instance so users can attach images to Chat messages.
File attachments are turned off by default.

Prerequisites:

- Administrator access.

To allow file attachments for an instance:

1. In the upper-right corner, select.
1. In the left sidebar, select.
1. Select.
1. In the section, under,
   select the checkbox.
1. Select.

You can also use the [application settings API](https://docs.gitlab.com/api/settings.md#update-application-settings)
to set the duo_workflow_file_attachments_enabled attribute.
