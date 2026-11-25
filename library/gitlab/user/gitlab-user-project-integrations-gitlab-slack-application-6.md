---
title: "GitLab for Slack app: Use GitLab Duo in Slack (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab for Slack app: Use GitLab Duo in Slack (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-5.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-7.md
---

# GitLab for Slack app

> Source: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab for Slack app: Use GitLab Duo in Slack (cont. 1).

## Use GitLab Duo in Slack (cont. 1)

When you connect your GitLab account:

- GitLab links your Slack identity to your own GitLab account.
- GitLab might ask you to let GitLab Duo read public Slack channels, so it can use conversation context in its answers.
- GitLab Duo acts on your behalf, using only your own GitLab and Slack permissions.
- GitLab does not share your data with other users in the channel.

If an error occurs, GitLab Duo reacts to your message with a locked padlock emoji and sends you a message with details about the issue.
This message is visible only to you.

To leave feedback on this feature's performance, use the thumbs up or thumbs down on any response.

GitLab Duo in Slack works in the following places:

- Public and private channels where the agent is a member of the channel. Mention @GitLab to start.
- Group direct messages that include the agent. Mention @GitLab to start.
- One-to-one direct messages with the agent, including when you open the agent from the Slack top bar.

GitLab Duo does not run in channels or direct messages shared with external organizations through Slack Connect.
An answer in these conversations could show people outside your organization content that only you can access.

In direct messages, GitLab Duo uses the earlier messages in the conversation as context.

Direct messages require the assistant:write, im:history, and
mpim:history permissions. If the GitLab for Slack app
was installed before these permissions were added, you must
reinstall the app before GitLab Duo responds in these places.

## GitLab for Slack app permissions

GitLab Duo requires the following additional GitLab for Slack app permissions:

| Scope               | Purpose |
|---------------------|---------|
| app_mentions:read | Receives events when users mention the bot in a channel. |
| assistant:write   | Marks the app as an agent that appears in the Slack top bar and shows a status while it works. |
| channels:history  | Reads conversation history in public channels to provide thread and channel context to the agent. |
| groups:history    | Reads conversation history in private channels to provide thread and channel context to the agent. |
| im:history        | Reads conversation history in direct messages with the agent. |
| mpim:history      | Reads conversation history in group direct messages that include the agent. |
| reactions:write   | Adds emoji reactions to messages to indicate agent lifecycle status. |

New installations receive the permissions that are available for your GitLab instance automatically.
The assistant:write, im:history, and mpim:history permissions are available only when the
slack_duo_agent_app feature flag is enabled. For more information, see the history.
Existing installations receive new permissions only after you
reinstall the GitLab for Slack app.
