---
title: "Control GitLab Duo availability: Clear the lock for a subgroup"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/turn_on_off
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Control GitLab Duo availability: Clear the lock for a subgroup."
relates_to: ["gitlab-user-gitlab-duo-turn-on-off", "gitlab-user-gitlab-duo-turn-on-off-3"]
---

# Control GitLab Duo availability

> Source: https://docs.gitlab.com/user/gitlab_duo/turn_on_off · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Control GitLab Duo availability: Clear the lock for a subgroup.

## Clear the lock for a subgroup

Prerequisites:

- Administrator access on a GitLab Dedicated instance.

To clear the admin lock for a subgroup:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **GitLab Duo**.
1. In the **GitLab Duo Core** section, select **Change configuration**.
1. In the **Group Duo availability** section, find the subgroup.
1. In the row for the subgroup, select **Reset override**.

The subgroup returns to the instance default.
Users with the Owner role for the subgroup can now control GitLab Duo availability.

## Turn GitLab Duo on or off

On GitLab.com, a GitLab Duo seat belongs to the user it is assigned to, not to the
group that assigned it. Turning GitLab Duo off for a group prevents members from
using GitLab Duo features with that group's projects, but it does not revoke their
seats. Members can still use GitLab Duo with projects in other groups where it is
turned on.

For Code Suggestions in the IDE, when the repository cannot be resolved to a GitLab
project, GitLab uses the user's default namespace for GitLab Duo instead. If GitLab
Duo is turned off for that namespace, Code Suggestions is unavailable.

## On GitLab.com

#### For a top-level group

Prerequisites:

- The Owner role for the top-level group.

To change GitLab Duo availability for a top-level group:

1. In the top bar, select **Search or go to** and find your top-level group.
1. Select **Settings** > **GitLab Duo**.
1. Select **Change configuration**.
1. Under **GitLab Duo availability**, select an option.
1. Select **Save changes**.

GitLab Duo availability changes for all subgroups and projects.

#### For a group or subgroup

Prerequisites:

- The Owner role for the group or subgroup.

To change GitLab Duo availability for a group or subgroup:

1. In the top bar, select **Search or go to** and find your group or subgroup.
1. Select **Settings** > **General**.
1. Expand **GitLab Duo features**.
1. Under **GitLab Duo availability**, select an option.
1. Select **Save changes**.

GitLab Duo availability changes for all subgroups and projects.

#### For a project

Prerequisites:

- The Maintainer or Owner role for the project.

To change GitLab Duo availability for a project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **GitLab Duo**.
1. Turn the **GitLab Duo** toggle on or off.
1. Select **Save changes**.

## On GitLab Self-Managed

#### For an instance

Prerequisites:

- Administrator access.
- An instance with one of the following:
  - An active GitLab Duo Pro, Enterprise, or Self-Hosted add-on with a paid license.
  - Active GitLab Credits.

To change GitLab Duo availability for an instance:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **GitLab Duo**.
1. Select **Change configuration**.
1. Under **GitLab Duo availability**, select an option.
1. Select **Save changes**.

#### For a group or subgroup

Prerequisites:

- The Owner role for the group or subgroup.

To change GitLab Duo availability for a group or subgroup:

1. In the top bar, select **Search or go to** and find your group or subgroup.
1. Select **Settings** > **General**.
1. Expand **GitLab Duo features**.
1. Under **GitLab Duo availability**, select an option.
1. Select **Save changes**.

GitLab Duo availability changes for all subgroups and projects.

#### For a project

Prerequisites:

- The Maintainer or Owner role for the project.

To change GitLab Duo availability for a project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **GitLab Duo**.
1. Turn the **GitLab Duo** toggle on or off.
1. Select **Save changes**.

## For earlier GitLab versions

For information on how to turn GitLab Duo on or off in earlier GitLab versions, see
[control GitLab Duo availability for earlier GitLab versions](turn_on_off_earlier.md).
