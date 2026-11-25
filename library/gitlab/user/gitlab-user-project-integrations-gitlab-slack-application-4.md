---
title: "GitLab for Slack app: Set up GitLab Duo in Slack"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab for Slack app: Set up GitLab Duo in Slack."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-3.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-5.md
---

# GitLab for Slack app

> Source: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab for Slack app: Set up GitLab Duo in Slack.

## Set up GitLab Duo in Slack

An Owner of a top-level group sets up GitLab Duo in Slack once for each Slack workspace.
After that, members of the group who meet the prerequisites can mention GitLab Duo in Slack.
Each user connects their own GitLab account
the first time they mention GitLab Duo.
For existing installations, reinstall the GitLab for Slack app
to grant the additional permissions required for GitLab Duo.

> [!note]
> GitLab Duo in Slack does not work in groups that
> [restrict access by IP address](https://docs.gitlab.com/user/group/access_and_permissions.md#restrict-group-access-by-ip-address),
> or in their subgroups and projects.
> Requests start from Slack servers, so GitLab cannot check the IP address of the user
> against the allowlist, and refuses the session.
> For more information, see [issue 639778](https://gitlab.com/gitlab-org/gitlab/-/work_items/639778).

Prerequisites:

- You must have the Owner role for a top-level group.
- [Turn on GitLab Duo](by-subject/gitlab/user/gitlab-user-gitlab-duo-turn-on-off.md) and the
  [GitLab Duo Agent Platform](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md)
  in the top-level group.
- On GitLab Self-Managed:
  - An administrator must enable the slack_duo_group and slack_duo_api_flow
    [feature flags](https://docs.gitlab.com/administration/feature_flags/_index.md).
  - [Turn on beta and experimental features](by-subject/gitlab/user/gitlab-user-gitlab-duo-turn-on-off.md)
    for the instance.

To set up GitLab Duo in Slack:

1. Install the GitLab for Slack app on the top-level group.
1. In the top bar, select and find your top-level group.
1. In the left sidebar, select >.
1. Select.
1. In the section, if GitLab Duo is off for the Slack workspace, turn the toggle on.
   If GitLab Duo cannot answer in Slack, the section lists the settings to fix.

## Set up GitLab Duo in Slack (cont. 1)

On GitLab Self-Managed, when an administrator installs the app for the instance,
only an administrator can
choose the GitLab Duo group of that Slack workspace.

## Choose where GitLab Duo runs

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/633566) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named slack_duo_group. Disabled by default.
  Also requires the slack_duo_api_flow feature flag. Disabled by default.
- [Enabled on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/work_items/638482) in GitLab 19.6.

> [!flag]
> On GitLab Self-Managed, the availability of this feature is controlled by feature flags.
> For more information, see the history.

Each Slack workspace has one GitLab Duo group: the top-level group where its GitLab Duo sessions run.
Until a group is chosen, GitLab Duo is off for the workspace.
When someone mentions GitLab Duo, the reply says who can turn it on.

The first top-level group that installs the GitLab for Slack app becomes the GitLab Duo group.
This happens only if the Slack workspace does not have a GitLab Duo group yet.
Installing the app on a subgroup or project does not choose a GitLab Duo group.
Reinstalling the app never moves GitLab Duo to another group.

#### Turn GitLab Duo on or off for a Slack workspace

Prerequisites:

- You must have the Owner role for the top-level group.
- The Slack workspace must be connected to the group.
  To connect it, install the GitLab for Slack app on the group.

To turn GitLab Duo on or off for a Slack workspace:

1. In the top bar, select Search or go to and find your top-level group.
1. In the left sidebar, select Settings > Integrations.
1. Select GitLab for Slack app.
1. In the GitLab Duo section, turn the toggle for the Slack workspace on or off.
   To turn GitLab Duo off, select Turn off GitLab Duo to confirm.

If GitLab Duo cannot answer in Slack, the section lists the settings to fix in the group.

Turning off GitLab Duo affects only new mentions in Slack.
Sessions that already run continue, and GitLab Duo in GitLab is not affected.
