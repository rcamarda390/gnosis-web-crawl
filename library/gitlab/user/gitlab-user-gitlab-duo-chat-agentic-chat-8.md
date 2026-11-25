---
title: "GitLab Duo Agentic Chat: Select a model"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agentic Chat: Select a model."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-7.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-9.md
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agentic Chat: Select a model.

## Select a model

- Offering: GitLab.com, GitLab Self-Managed

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/19251) in GitLab 18.4 as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) feature with a [flag](https://docs.gitlab.com/administration/feature_flags/_index.md) called ai_user_model_switching. Disabled by default.
- [Enabled](https://gitlab.com/gitlab-org/gitlab/-/issues/560319) in GitLab 18.4.
- [Available on GitLab Self-Managed](https://gitlab.com/groups/gitlab-org/-/epics/19344) in GitLab 18.6.
- [Added](https://gitlab.com/groups/gitlab-org/-/epics/19345) to VS Code and JetBrains IDEs in GitLab 18.6.
- Feature flag ai_user_model_switching [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/214042) in GitLab 18.7.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/569140) in GitLab 18.8.

When you use Chat in the GitLab UI, VS Code, or a JetBrains IDE, you can select
the model to use for conversations.

If you open a previous chat from the chat history and continue that conversation,
Chat uses the model that you previously selected.

If you select a new model when in an existing conversation, Chat continues the
current conversation with the newly selected model.

Prerequisites:

- A user with the Owner role for the top-level group has not pinned a model for Agentic Chat.
  If they [selected a non-default model without restricting Agentic Chat to specific models](by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection.md),
  the model is pinned and cannot be changed.
  Otherwise, you can choose from the available models.
- You must be using Chat in the top-level group. You cannot change the model if you access Chat in the organization.

GitLab Self-Managed:

## Select a model (cont. 1)

- An administrator has not pinned a model for Agentic Chat.
  If they [selected a non-default model without restricting Agentic Chat to specific models](https://docs.gitlab.com/administration/gitlab_duo/model_selection.md#select-a-model-for-agentic-chat),
  the model is pinned and cannot be changed.
  Otherwise, you can choose from the available models.
- Your instance must be connected to the GitLab AI Gateway.

To select a model:

- In the GitLab UI:
  1. Under the chat text box, ensure the Agentic toggle is turned on.
  1. Select a model from the dropdown list.
- In your IDE:
  1. Open the Agent Platform panel:
     - In VS Code, in the Secondary Side Bar, select GitLab Duo.
     - In JetBrains IDEs, on the right tool window bar, select GitLab Duo Agent Platform .
  1. If you use the classic layout, select the Chat tab.
  1. Select a model from the dropdown list.
