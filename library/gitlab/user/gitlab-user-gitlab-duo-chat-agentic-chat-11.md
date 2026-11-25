---
title: "GitLab Duo Agentic Chat: Web search (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agentic Chat: Web search (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-10.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-12.md
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agentic Chat: Web search (cont. 1).

## Web search (cont. 1)

When Chat searches the web, the model writes a search query from your conversation and
sends the query to a search service. The search service depends on the model provider.
For more information, see search services.

> [!warning]
> The search query might include content from your conversation.
> Do not include sensitive information in a conversation that uses web search.
>
> Web search might not respect your data residency choices.
> For example, the Amazon Bedrock AgentCore web search connector runs only in the AWS us-east-1 region.

Web search is limited for each model call:

- Anthropic models: up to five web searches.
- OpenAI models: up to five web search and page read calls.

Chat can make more than one model call to answer a message,
so the total for one message can be higher than five.

To stop web search from reaching specific domains, block domains for web search.

If web search is not allowed for your group or instance, the Web search toggle is turned off
and you cannot change the toggle. A note at the bottom of the menu tells you who can allow web search.
On GitLab.com, the toggle and note show only in projects and groups that you are a member of
and that belong to a top-level group. For example, they do not show in your personal namespace.

## Allow web search for a group

On GitLab.com, allow web search for a top-level group so users in the group can use web search
in their Chat conversations. The setting applies to all subgroups and projects in the group.

On GitLab Self-Managed and GitLab Dedicated, the group setting is not available.
Instead, an administrator allows web search for the instance.

Prerequisites:

- You must have the Owner role for the top-level group.

To allow web search for a group:

1. In the top bar, select Search or go to and find your top-level group.
1. In the left sidebar, select Settings > GitLab Duo.
1. Select Change configuration.
1. In the Data and privacy section, under Web search, select the Allow web search checkbox.
1. Select Save changes.

To allow web search for a group, you can also [use the API](https://docs.gitlab.com/api/groups.md#options-for-ai_settings_attributes)
to set the web_search_enabled attribute.

## Allow web search for an instance

On GitLab Self-Managed and GitLab Dedicated, allow web search for the instance so users
can use web search in their Chat conversations in any group or project.
This setting is the only one that controls web search on the instance.
It is off by default.

Prerequisites:

- Administrator access.
- An instance with one of the following:
  - An active GitLab Duo Pro, Enterprise, or Self-Hosted add-on with a paid license.
  - Active GitLab Credits.

To allow web search for an instance:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select GitLab Duo.
1. Select Change configuration.
1. In the Data and privacy section, under Web search, select the Allow web search checkbox.
1. Select Save changes.

To allow web search for an instance, you can also use the webSearchEnabled argument of the
[duoSettingsUpdate](https://docs.gitlab.com/api/graphql/reference/mutations.md#duosettingsupdate) GraphQL mutation.
