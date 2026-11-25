---
title: "GitLab for Slack app: Choose where GitLab Duo runs (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab for Slack app: Choose where GitLab Duo runs (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-4.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application-6.md
---

# GitLab for Slack app

> Source: https://docs.gitlab.com/user/project/integrations/gitlab_slack_application · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab for Slack app: Choose where GitLab Duo runs (cont. 1).

## Choose where GitLab Duo runs (cont. 1)

A Slack workspace has only one GitLab Duo group.
If another group already runs GitLab Duo for the workspace, the GitLab Duo section says so.
The section names that group only if you can view it.
To move GitLab Duo to your group, an Owner of the other group must turn it off first.

GitLab Duo turns off for the Slack workspace when the GitLab Duo group:

- Is archived or scheduled for deletion.
- Is transferred and is no longer a top-level group.
- No longer has an installation of the GitLab for Slack app for the workspace, in the group or
  in any of its subgroups or projects.

The GitLab for Slack app settings of subgroups and projects show where GitLab Duo runs for their
Slack workspace, and who can change it.
Notification and slash command settings are not affected.

#### Choose the GitLab Duo group of the instance workspace

- Offering: GitLab Self-Managed

When an administrator installs the GitLab for Slack app for the instance, only an administrator
chooses the GitLab Duo group of that Slack workspace.
Installing the app on a group does not choose the GitLab Duo group of that Slack workspace.

Prerequisites:

- You must be an administrator.

To choose the GitLab Duo group of the Slack workspace installed for the instance:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select Settings > Integrations.
1. Select GitLab for Slack app.
1. In the GitLab Duo section, from the Choose a top-level group dropdown list, select a group.
1. Select Turn on GitLab Duo.

To move GitLab Duo to another group, select the other group, then select Move GitLab Duo.
To turn GitLab Duo off, select Turn off GitLab Duo, then select Turn off GitLab Duo again to confirm.

## Use GitLab Duo in Slack

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/641673) in GitLab 19.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named duo_interactive_flow_authorization to require at least the Guest role, instead of the Developer role. Disabled by default.

> [!flag]
> The availability of the Guest role requirement is controlled by a feature flag.
> For more information, see the history.

Each user must connect their own GitLab account the first time they mention GitLab Duo.
Without a linked account, GitLab Duo does not run your request.

Prerequisites:

- GitLab Duo in Slack must be set up.
- You must have at least the Guest role for the GitLab Duo group, or for a subgroup or project in it,
  and be able to use [GitLab Duo Agentic Chat](by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md) there.
  The Minimal Access role on its own is not enough.
  If the duo_interactive_flow_authorization feature flag is disabled,
  you must have at least the Developer role for the GitLab Duo group instead.
- If the subscription has a GitLab Duo add-on with seats,
  you must have an [assigned seat](https://docs.gitlab.com/subscriptions/subscription-add-ons.md#assign-gitlab-duo-seats).
  On GitLab.com, the subscription of the GitLab Duo group applies.
  On GitLab Self-Managed, the subscription of the instance applies.

To use GitLab Duo in Slack:

1. Invite the app to a channel with /invite @GitLab.
1. In the Slack channel or in a thread in the channel, type @GitLab followed by your request
   (for example, @GitLab create an issue to track this bug).
1. The first time you type @GitLab, GitLab sends you a private reply with a link to connect your GitLab account.
   Select the link, and follow the prompts to connect your Slack and GitLab accounts.
1. In Slack, type @GitLab followed by your request again.
1. GitLab Duo acknowledges your request and starts working on the task.
1. When the task is complete, GitLab Duo posts a threaded reply with the result.
