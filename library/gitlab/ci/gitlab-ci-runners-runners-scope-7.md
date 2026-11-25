---
title: "Manage runners: Prevent a project runner from being enabled for other projects"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/runners_scope
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage runners: Prevent a project runner from being enabled for other projects."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-6.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-8.md
---

# Manage runners

> Source: https://docs.gitlab.com/ci/runners/runners_scope · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage runners: Prevent a project runner from being enabled for other projects.

## Prevent a project runner from being enabled for other projects

You can configure a project runner so it is "locked" and cannot be enabled for other projects.
This setting can be enabled when you first [register a runner](https://docs.gitlab.com/runner/register/),
but can also be changed later.

To lock or unlock a project runner:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. Find the project runner you want to lock or unlock. Make sure it's enabled. You cannot lock instance or group runners.
1. Select .
1. Select the checkbox.
1. Select.

## Runner statuses

A runner can have one of the following statuses.

| Status  | Description |
|---------|-------------|
| online  | The runner has contacted GitLab in the last 2 hours and is available to run jobs. |
| offline | The runner has not contacted GitLab in more than 2 hours and is not available to run jobs. Check the runner to see if you can bring it online. |
| stale   | The runner has not contacted GitLab in more than 7 days. If the runner was created more than 7 days ago, but it never contacted the instance, it is also considered stale. |
| never_contacted | The runner has never contacted GitLab. To make the runner contact GitLab, run gitlab-runner run. |

## Stale runner manager cleanup

GitLab periodically deletes stale runner managers to maintain a lean database.
If a runner contacts the GitLab instance, the connection is recreated.

## View statistics for runner performance

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

As an administrator, you can view runner statistics to learn about the performance of your runner fleet.

The value is calculated by sampling the queue duration of the
most recent 100 jobs that were run by Instance runners. Jobs from only the latest 5000
runners are considered.

The median is a value that falls into the 50th percentile. Half of the jobs
queue longer than the median value, and half queue for less time than the
median value.

To view runner statistics:

1. In the upper-right corner, select.
1. In the left sidebar, select >.
1. Select.

## Determine which runners need to be upgraded

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Prerequisites:

- Administrator access to view instance runners.
- The Maintainer or Owner role to view group runners.

The version of GitLab Runner used by your runners should be
[kept up-to-date](https://docs.gitlab.com/runner/#gitlab-runner-versions).

To determine which runners need to be upgraded:

1. View the list of runners:
   - For a group:
     1. In the top bar, select and find your group.
     1. Select >.
   - For the instance:
     1. In the upper-right corner, select.
     1. Select >.

1. Above the list of runners, view the status:
   - : The runner does not have the latest PATCH version, which may make it vulnerable
     to security or high severity bugs. Or, the runner is one or more MAJOR versions behind your GitLab instance, so some features may not be available or work properly.
   - : Newer versions are available but upgrading is not critical.

1. Filter the list by status to view which individual runners need to be upgraded.
