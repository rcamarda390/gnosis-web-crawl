---
title: "GitLab Duo Agentic Chat: Allow file attachments for a group"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agentic Chat: Allow file attachments for a group."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-9.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-11.md
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agentic Chat: Allow file attachments for a group.

## Allow file attachments for a group

- Offering: GitLab.com

Allow file attachments for a top-level group so users in the group can attach images to Chat messages.
The setting applies to all subgroups and projects in the group.

Prerequisites:

- You must have the Owner role for the top-level group.

To allow file attachments for a group:

1. In the top bar, select Search or go to and find your top-level group.
1. In the left sidebar, select Settings > GitLab Duo.
1. Select Change configuration.
1. In the Data and privacy section, under File attachments, select the Allow file attachments checkbox.
1. Select Save changes.

To allow file attachments for a group, you can also [use the API](https://docs.gitlab.com/api/groups.md#options-for-ai_settings_attributes)
to set the duo_workflow_file_attachments_enabled attribute.

When a user changes the Allow file attachments setting for a group,
GitLab creates a duo_workflow_file_attachments_enabled_updated audit event.

## Attach an image to a message

Prerequisites:

- On GitLab.com, a group Owner must allow file attachments for the top-level group.
- On GitLab Self-Managed and GitLab Dedicated, an administrator must
  allow file attachments for the instance.

To attach an image to a message:

1. On the GitLab Duo sidebar, open a new or existing Chat conversation.
1. In the Chat text box, select Add or enable .
1. Select Attach image, then select one or more images.
1. Enter your message and send it.

You can also paste an image into the Chat text box or drag an image onto the
GitLab Duo sidebar.

## Web search

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/219759) in GitLab 18.9 as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment) with a [flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named dap_web_search. Disabled by default.
- Group setting to allow web search [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/253643) in GitLab 19.4.
- Audit event for web searches [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/604065) in GitLab 19.5.
- Instance setting to allow web search on GitLab Self-Managed and GitLab Dedicated [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/637200) in GitLab 19.6. The group setting applies only on GitLab.com.
- [Enabled on GitLab.com, GitLab Self-Managed, and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/work_items/587158) in GitLab 19.6.
- Web search toggle shown when web search is not allowed [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/20480) in GitLab 19.7 with a [flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named dap_web_search_unavailable_hint. Disabled by default.
- Web search [turned on by default](https://gitlab.com/gitlab-org/gitlab/-/work_items/641684) in new conversations in GitLab 19.7.
- Setting to block domains [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/604066) in GitLab 19.7.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

Use web search to ask Chat questions that need current information. Chat finds the answer
by searching the web and reading web pages. For example, you can ask about the latest version of a package,
the status of a security advisory, or the documentation for a third-party tool.
