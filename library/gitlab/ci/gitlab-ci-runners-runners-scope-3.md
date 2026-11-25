---
title: "Manage runners: How instance runners pick jobs"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/runners_scope
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage runners: How instance runners pick jobs."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-2.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-4.md
---

# Manage runners

> Source: https://docs.gitlab.com/ci/runners/runners_scope · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage runners: How instance runners pick jobs.

## How instance runners pick jobs

Instance runners process jobs by using a fair usage queue. This queue prevents
projects from creating hundreds of jobs and using all available
instance runner resources.

The fair usage queue algorithm assigns jobs based on the projects that have the
fewest number of jobs already running on instance runners.

For example, if these jobs are in the queue:

- Job 1 for Project 1
- Job 2 for Project 1
- Job 3 for Project 1
- Job 4 for Project 2
- Job 5 for Project 2
- Job 6 for Project 3

When several CI/CD jobs run concurrently, the fair usage algorithm assigns jobs in this order:

1. Job 1 is first, because it has the lowest job number from projects with no running jobs (that is, all projects).
1. Job 4 is next, because 4 is now the lowest job number from projects with no running jobs (Project 1 has a job running).
1. Job 6 is next, because 6 is now the lowest job number from projects with no running jobs (Projects 1 and 2 have jobs running).
1. Job 2 is next, because, of projects with the lowest number of jobs running (each has 1), it is the lowest job number.
1. Job 5 is next, because Project 1 now has 2 jobs running and Job 5 is the lowest remaining job number between Projects 2 and 3.
1. Finally, Job 3 is next because it's the only job left.

When only one job runs at a time, the fair usage algorithm assigns jobs in this order:

## How instance runners pick jobs (cont. 1)

1. Job 1 is chosen first, because it has the lowest job number from projects with no running jobs (that is, all projects).
1. Job 1 finishes.
1. Job 2 is next, because, having finished Job 1, all projects have 0 jobs running again, and 2 is the lowest available job number.
1. Job 4 is next, because with Project 1 running a Job, 4 is the lowest number from projects running no jobs (Projects 2 and 3).
1. Job 4 finishes.
1. Job 5 is next, because having finished Job 4, Project 2 has no jobs running again.
1. Job 6 is next, because Project 3 is the only project left with no running jobs.
1. Finally, Job 3 is next because it's the only job left.

## Group runners

Use group runners when you want all projects in a group
to have access to a set of runners.

Group runners process jobs by using a first in, first out queue.

## Create a group runner with a runner authentication token

Prerequisites:

- You must have the Owner role for the group.

You can create a group runner for GitLab Self-Managed or for GitLab.com.
When you create a runner, it is assigned a runner authentication token that you use to register it.
The runner uses the token to authenticate with GitLab when it picks up jobs from the job queue.

To create a group runner:

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. Select.
1. In the section, in the field, enter the job tags to specify jobs the runner can run.
   If there are no job tags for this runner, select.
1. Optional. In the field, add a runner description
   that displays in GitLab.
1. Optional. In the section, add additional configurations.
1. Select.
1. Select the platform where GitLab Runner is installed.
1. Complete the onscreen instructions:
   - For Linux, macOS, and Windows, when prompted by the command line:
     - For the GitLab instance URL, use the URL for your GitLab instance. For example, if your project
       is hosted on gitlab.example.com/yourname/yourproject, your GitLab instance URL is https://gitlab.example.com.
     - For the executor, enter the type of [executor](https://docs.gitlab.com/runner/executors/).
       The executor is the environment where the runner executes the job.
   - For Google Cloud, see [Provisioning runners in Google Cloud](https://docs.gitlab.com/ci/runners/provision_runners_google_cloud.md).

You can also [use the API](https://docs.gitlab.com/api/users.md#create-a-runner-linked-to-a-user) to create a runner.

> [!note]
> The runner authentication token displays in the UI for only a short period of time during registration.
