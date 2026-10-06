---
title: "Manage runners: Determine which runners need to be upgraded"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/runners_scope
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Manage runners: Determine which runners need to be upgraded."
relates_to: ["gitlab-ci-runners-runners-scope", "gitlab-ci-runners-runners-scope-8", "gitlab-ci-runners-runners-scope-10"]
---

# Manage runners

> Source: https://docs.gitlab.com/ci/runners/runners_scope · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Manage runners: Determine which runners need to be upgraded.

## Determine which runners need to be upgraded

{{< details >}}

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Prerequisites:

- Administrator access to view instance runners.
- The Maintainer or Owner role to view group runners.

The version of GitLab Runner used by your runners should be
[kept up-to-date](https://docs.gitlab.com/runner/#gitlab-runner-versions).

To determine which runners need to be upgraded:

1. View the list of runners:
   - For a group:
     1. In the top bar, select **Search or go to** and find your group.
     1. Select **Build** > **Runners**.
   - For the instance:
     1. In the upper-right corner, select **Admin**.
     1. Select **CI/CD** > **Runners**.

1. Above the list of runners, view the status:
   - **Outdated - recommended**: The runner does not have the latest `PATCH` version, which may make it vulnerable
     to security or high severity bugs. Or, the runner is one or more `MAJOR` versions behind your GitLab instance, so some features may not be available or work properly.
   - **Outdated - available**: Newer versions are available but upgrading is not critical.

1. Filter the list by status to view which individual runners need to be upgraded.

## Determine the IP address of a runner

To troubleshoot runner issues, you might need to know the runner's IP address.
GitLab stores and displays the IP address by viewing the source of the
HTTP requests when the runner polls for jobs.
GitLab automatically updates the runner's IP address whenever it is updated.

The IP address for instance runners and project runners can be found in
different places.

### Determine the IP address of an instance runner

Prerequisites:

- You must have administrator access to the instance.

To determine the IP address of an instance runner:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **CI/CD** > **Runners**.
1. Find the runner in the table and view the **IP Address** column.

![Admin area showing the IP address column for an instance runner](img/shared_runner_ip_address_v14_5.png)

### Determine the IP address of a project runner

To find the IP address of a runner for a project,
you must have the Owner role for the
project.

1. Go to the project's **Settings** > **CI/CD** and expand the **Runners** section.
1. Select the runner name and find the **IP Address** row.

![Runner details page showing the IP address field for a project runner](img/project_runner_ip_address_v17_6.png)

## Add maintenance notes to runner configuration

{{< details >}}

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- [Introduced for groups and projects](https://gitlab.com/gitlab-org/gitlab/-/issues/422621) in GitLab 18.2.

{{< /history >}}

You can add a maintenance note to document the runner. Users who can edit the runner
see the note when they view the runner details.

Use this feature to inform others about consequences or problems related to changing the runner configuration.
