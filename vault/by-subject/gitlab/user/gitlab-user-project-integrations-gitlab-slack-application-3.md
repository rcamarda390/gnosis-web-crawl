---
title: "GitLab for Slack app: Prerequisites"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab for Slack app: Prerequisites."
relates_to: ["gitlab-user-project-integrations-gitlab-slack-application", "gitlab-user-project-integrations-gitlab-slack-application-2", "gitlab-user-project-integrations-gitlab-slack-application-4"]
---

# GitLab for Slack app

> Source: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab for Slack app: Prerequisites.

## Prerequisites

- [Turn on the GitLab Duo Agent Platform](../../duo_agent_platform/turn_on_off.md#turn-gitlab-duo-agent-platform-on-or-off).
- [Turn on beta and experimental features](../../gitlab_duo/turn_on_off.md#turn-on-beta-and-experimental-features).
- Link a Slack account to your GitLab account.
  If your accounts are not linked, GitLab sends you a message
  with a link to authorize the connection on first mention.
- [Set a default GitLab Duo namespace](../../profile/preferences.md#set-a-default-gitlab-duo-namespace).
- Turn on the [Developer Flow](../merge_requests/developer.md) for the top-level group.
- Add the GitLab bot to the Slack channel where you want to use it.
- For existing installations, [reinstall the GitLab for Slack app](#reinstall-the-gitlab-for-slack-app)
  to grant the additional permissions required for GitLab Duo.

## Use GitLab Duo in Slack

To use GitLab Duo in Slack:

1. Invite the app to a channel with `/invite @GitLab`.
1. In the Slack channel or in a thread in the channel, type `@GitLab` followed by your request
   (for example, `@GitLab create an issue to track this bug`).
1. The first time you type `@GitLab`, GitLab sends you a message with a link to connect your Slack and GitLab accounts.
1. GitLab Duo acknowledges your request and starts working on the task.
1. When the task is complete, GitLab Duo posts a threaded reply with the result.

If an error occurs, GitLab Duo reacts to your message with a locked padlock emoji and sends you a message with details about the issue.
This message is visible only to you.

To leave feedback on this feature's performance, use the thumbs up or thumbs down on any response.

GitLab Duo in Slack works in the following places:

- Public and private channels where the agent is a member of the channel. Mention `@GitLab` to start.
- Group direct messages that include the agent. GitLab Duo responds to every message, with or without a mention.
- One-to-one direct messages with the agent, including when you open the agent from the Slack top bar.

In direct messages, GitLab Duo uses the earlier messages in the conversation as context.

Direct messages require the `assistant:write`, `im:history`, and
`mpim:history` [permissions](#gitlab-for-slack-app-permissions). If the GitLab for Slack app
was installed before these permissions were added, you must
[reinstall the app](#reinstall-the-gitlab-for-slack-app) before GitLab Duo responds in these places.

## Workspace project

When you first use GitLab Duo from Slack, a workspace project called `duo-workspace`
is automatically created in your default GitLab Duo namespace. This project serves as the
execution environment for any flows triggered from Slack.

You can customize the agent behavior in the workspace project.
For more information, see [Developer Flow](../merge_requests/developer.md).

## GitLab for Slack app permissions

GitLab Duo requires the following additional GitLab for Slack app permissions:

| Scope               | Purpose |
|---------------------|---------|
| `app_mentions:read` | Receives events when users mention the bot in a channel. |
| `assistant:write`   | Marks the app as an agent that appears in the Slack top bar and shows a status while it works. |
| `channels:history`  | Reads conversation history in public channels to provide thread and channel context to the agent. |
| `groups:history`    | Reads conversation history in private channels to provide thread and channel context to the agent. |
| `im:history`        | Reads conversation history in direct messages with the agent. |
| `mpim:history`      | Reads conversation history in group direct messages that include the agent. |
| `reactions:write`   | Adds emoji reactions to messages to indicate agent lifecycle status. |

New installations receive these permissions automatically.
Existing installations receive these permissions only after you
[reinstall the GitLab for Slack app](#reinstall-the-gitlab-for-slack-app).
