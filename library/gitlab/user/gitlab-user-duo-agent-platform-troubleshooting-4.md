---
title: "Troubleshooting the GitLab Duo Agent Platform: Group membership locked"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Troubleshooting the GitLab Duo Agent Platform: Group membership locked."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting-3.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-troubleshooting-5.md
---

# Troubleshooting the GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform/troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting the GitLab Duo Agent Platform: Group membership locked.

## Group membership locked

If [membership is locked](https://docs.gitlab.com/user/group/access_and_permissions.md#prevent-members-from-being-added-to-projects-in-a-group) for the top-level group, foundational flows silently fail because the service account cannot be
added to the required projects.

To resolve this issue:

1. In the top bar, select Search or go to and find your top-level group.
1. In the left sidebar, select Settings > General.
1. Expand Permissions and group features.
1. Clear the Users cannot be added to projects in this group checkbox, then select Save changes.
1. [Turn off foundational flows](https://docs.gitlab.com/user/duo_agent_platform/flows/foundational_flows/_index.md#turn-foundational-flows-on-or-off), then select Save changes.
1. Turn the foundational flows back on, then select Save changes.
1. Select the Users cannot be added to projects in this group checkbox, then select
   Save changes.

## Default GitLab Duo namespace not set

In GitLab 18.3 and later, when you belong to multiple GitLab Duo namespaces and
no default namespace is set, the GitLab Duo Agent Platform is turned off.

In GitLab 18.8 and earlier, you might see the following error message:

```plaintext
Something went wrong while requesting a review from GitLab Duo.
```

In GitLab 18.9 and later, you might get a namespace-related error.

To resolve this issue, [set a default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#set-a-default-gitlab-duo-namespace).

## Service account remains a project member after foundational flows are turned off

After you turn off foundational flows, the service account for a flow might remain a member of projects in the group.
This issue is tracked in [issue 586410](https://gitlab.com/gitlab-org/gitlab/-/work_items/586410).

A remaining membership does not show that the service account accessed the project.
To check for activity, see [investigate activity by a service account](by-subject/gitlab/user/gitlab-user-duo-agent-platform-composite-identity.md).

To check whether the service account is a member of a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Members.
1. Search for the service account username, similar to duo-<flow_name>-<top_level_group_name>.
1. In the Source column, check where the membership comes from.

GitLab adds foundational flow service accounts as direct members of each project.
If the Source column shows a parent group, someone added the service account to that group.
Remove the service account from that group.

To remove the service account, [remove the member from each project](by-subject/gitlab/user/gitlab-user-project-members.md).
GitLab adds the service account to the project again when you turn on the flow again or when the flow runs in the project.

You can also [delete the service account](https://docs.gitlab.com/user/profile/service_accounts.md#delete-a-service-account) from the top-level group.
Before you delete the service account, collect any data you need.
