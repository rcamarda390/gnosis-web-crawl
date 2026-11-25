---
title: "GitLab Duo Agentic Chat: Approve tools in your local environment"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agentic Chat: Approve tools in your local environment."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-13.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-15.md
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agentic Chat: Approve tools in your local environment.

## Approve tools in your local environment

Prerequisites:

- Tool approvals are turned on for your group or instance.
- For GitLab Duo Chat in your local environment, install and configure one of the following:
  - [GitLab for VS Code](https://docs.gitlab.com/editor_extensions/visual_studio_code/setup.md) 6.72.0 or later.
  - [GitLab Duo plugin for JetBrains IDEs](https://docs.gitlab.com/editor_extensions/jetbrains_ide/setup.md) 3.33.0 or later.
  - [GitLab Duo CLI](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli.md) 8.80.0 or later.

To approve or deny a tool for your current session:

1. When a tool approval prompt appears, select the dropdown next to the approval button.
1. Select one of the following options:
   - Approve: Chat can use the tool with these arguments once.
   - Approve for session: Chat can use the tool with these arguments for the remainder of the
     session. Different arguments require additional approval.
   - Deny: Chat cannot use the tool.

All approvals reset when you start a new conversation.

## Chat feature comparison

| Capability                                     | GitLab Duo Non-Agentic Chat                                              | GitLab Duo Agentic Chat                                                                                           |
| ---------------------------------------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------- |
| Ask general programming questions              | Yes                                                                      | Yes                                                                                                               |
| Get answers about an open file in the editor   | Yes                                                                      | Yes. Provide the path of the file in your question.                                                               |
| Provide context about specified files          | Yes. Use /include to add a file to the conversation.[^not-in-ide-chat] | Yes. Provide the path of the file in your question. In the new IDE layout, you can also type @ to add the file. |
| Autonomously search project contents           | No                                                                       | Yes                                                                                                               |
| Autonomously create files and change files     | No                                                                       | Yes. Ask it to change files. It might overwrite changes that you have made manually and have not committed yet.   |
| Retrieve issues and MRs without specifying IDs | No                                                                       | Yes. Search by other criteria. For example, an MR or issue's title or assignee.                                   |
