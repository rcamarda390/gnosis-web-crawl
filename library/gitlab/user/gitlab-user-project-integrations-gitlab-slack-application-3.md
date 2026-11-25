---
title: "GitLab for Slack app: GitLab Duo"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab for Slack app: GitLab Duo."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-2.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-4.md
---

# GitLab for Slack app

> Source: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab for Slack app: GitLab Duo.

## GitLab Duo

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated
- Status: Limited availability

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/590434) in GitLab 19.1 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named slack_duo_agent. Disabled by default. This feature is an [experiment](https://docs.gitlab.com/policy/development_stages_support.md).
- [Enabled on GitLab.com, GitLab Self-Managed, and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/254087) in GitLab 19.4.
- Feature flag slack_duo_agent [removed](https://gitlab.com/gitlab-org/gitlab/-/work_items/592185) in GitLab 19.6.
- Direct messages and the Slack top bar agent [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/606312) in GitLab 19.5 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named slack_duo_agent_app. Disabled by default.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/638482) from experiment to limited availability on GitLab.com in GitLab 19.6.
  On GitLab Self-Managed and GitLab Dedicated, this feature is still an experiment.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.
> On GitLab Self-Managed and GitLab Dedicated, this feature is available for testing, but not ready for production use.

> [!note]
> If you use multiple Slack installations without Slack Enterprise Grid, Slack rate limits GitLab Duo to 15 conversation objects in each minute.
> This prevents the integration from functioning because a single invocation requests 50 messages from the channel history to use as context.
> To avoid rate limits for GitLab Duo in Slack, keep all of your Slack workspaces in a single Enterprise Grid organization.

## GitLab Duo (cont. 1)

You can interact with [GitLab Duo](by-subject/gitlab/user/gitlab-user-gitlab-duo.md) directly from Slack by mentioning the
GitLab bot in any channel or thread where the bot is present. GitLab Duo reads the full
conversation thread and recent channel history as context, runs a flow, and posts the
result back to the Slack thread.

For example, you can ask GitLab Duo to do the following:

- Turn a conversation into a GitLab issue.
- Search for existing issues or merge requests.
- Summarize a discussion thread.
- Answer questions about your projects.

Each interaction runs a GitLab Duo Agent session and consumes GitLab Credits.
All sessions from a Slack workspace run in one top-level group,
the GitLab Duo group of the workspace.
The sessions use the GitLab Duo settings of that group and, on GitLab.com, its GitLab Credits.
GitLab Duo acts with the permissions of the person who mentions it.

When mentioned in a channel, the agent reads recent messages from that channel as context for its response.
Messages posted after the one it is responding to are not included.
After users interact with GitLab Duo, it creates an agent session that is visible only to the person who invoked it.

> [!note]
> When you mention the GitLab bot in a thread, the full conversation content
> (including messages from all participants) is sent to a large language model (LLM)
> to generate a response. Do not share sensitive information in threads where you
> mention GitLab Duo.
