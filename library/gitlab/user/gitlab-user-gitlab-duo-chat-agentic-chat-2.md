---
title: "GitLab Duo Agentic Chat: GitLab Duo Agentic Chat (continued 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agentic Chat: GitLab Duo Agentic Chat (continued 3)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-3.md
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agentic Chat: GitLab Duo Agentic Chat (continued 3).

## GitLab Duo Agentic Chat (continued 3)

- Search projects to find relevant issues, merge requests, and other artifacts using keyword-based search (not semantic search).
- Access files in your local project without manually specifying file paths.
- Create and edit files in multiple locations.
- Retrieve resources like issues, merge requests, and CI/CD pipelines.
- Analyze multiple sources to provide complete answers.
  Use [Model Context Protocol](by-subject/gitlab/user/gitlab-user-gitlab-duo-model-context-protocol.md) to
  connect to external data sources and tools.
- Provide customized responses by using your customized rules.
- Create commits, when you use Chat in the GitLab UI.

<i class="fa-youtube-play" aria-hidden="true"></i>
For an overview, see [GitLab Duo Chat (agentic)](https://youtu.be/uG9-QLAJrrg?si=c25SR7DoRAep7jvQ).

Share your feedback in [issue 542198](https://gitlab.com/gitlab-org/gitlab/-/issues/542198).

## Use GitLab Duo Chat

You can use GitLab Duo Chat in:

- The GitLab UI.
- VS Code.
- A JetBrains IDE.
- Visual Studio for Windows.

With the [GitLab Duo CLI](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli.md), you can also use Agentic Chat
in your terminal.

## Use GitLab Duo Chat in the GitLab UI

- Ability for Chat to remember your most recent conversation [added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/203653) in GitLab 18.4.
- New navigation and GitLab Duo sidebar introduced on GitLab.com in GitLab 18.6 with a [flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named paneled_view. Enabled by default.
- Previous navigation instructions removed in GitLab 18.7.
- New navigation and GitLab Duo sidebar [generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/574049) in GitLab 18.8. Feature flag paneled_view removed.
- Ability to retry the previous question [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/21289) in GitLab 19.5 with a [flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named agentic_manual_retry_for_duo_chat_responses. Disabled by default.
- Ability to retry the previous question [generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/601522) in GitLab 19.5. Feature flag agentic_manual_retry_for_duo_chat_responses removed.

Prerequisites:

- Meet the [GitLab Duo Agent Platform prerequisites](by-subject/gitlab/user/gitlab-user-duo-agent-platform.md).
- Set a [default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#set-a-default-gitlab-duo-namespace).

To use Chat in the GitLab UI:

1. In the top bar, select Search or go to and find your project.
1. On the GitLab Duo sidebar, select either Add new chat 
   or Current GitLab Duo Chat .

   If you have selected a new chat, from the dropdown list, select an agent.

   A Chat conversation opens in the GitLab Duo sidebar on the right side of your screen.
