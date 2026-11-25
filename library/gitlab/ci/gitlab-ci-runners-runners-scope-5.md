---
title: "Manage runners: Clean up stale group runners"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/runners_scope
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage runners: Clean up stale group runners."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-4.md
  - by-subject/gitlab/ci/gitlab-ci-runners-runners-scope-6.md
---

# Manage runners

> Source: https://docs.gitlab.com/ci/runners/runners_scope · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage runners: Clean up stale group runners.

## Clean up stale group runners

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Prerequisites:

- You must have the Owner role for the group.

You can clean up group runners that have been inactive for more than seven days.

Group runners are those that were created in a specific group.

1. In the top bar, select and find your group.
1. In the left sidebar, select >.
1. Expand.
1. Turn on the toggle.

#### View stale runner cleanup logs

You can check the [Sidekiq logs](https://docs.gitlab.com/administration/logs/_index.md#sidekiq-logs) to see the cleanup result. In Kibana you can use the following query:

```json
{
  "query": {
    "match_phrase": {
      "json.class.keyword": "Ci::Runners::StaleGroupRunnersPruneCronWorker"
    }
  }
}
```

Filter entries where stale runners were removed:

```json
{
  "query": {
    "range": {
      "json.extra.ci_runners_stale_group_runners_prune_cron_worker.total_pruned": {
        "gte": 1,
        "lt": null
      }
    }
  }
}
```

## Project runners

Use project runners when you want to use runners for specific projects. For example,
when you have:

- Jobs with specific requirements, like a deploy job that requires credentials.
- Projects with a lot of CI activity that can benefit from being separate from other runners.

You can set up a project runner to be used by multiple projects. Project runners
must be enabled for each project explicitly.

Project runners process jobs by using a first in, first out ([FIFO](https://en.wikipedia.org/wiki/FIFO_(computing_and_electronics))) queue.

> [!note]
> Project runners are not automatically enabled for forked projects.
> A fork does copy the CI/CD settings of the cloned repository.

## Project runner ownership

When a runner first connects to a project, that project becomes the runner's owner.

If you delete the owner project:

1. GitLab finds all other projects that share the runner.
1. GitLab assigns ownership to the project with the oldest association.
1. If no other projects share the runner, GitLab deletes the runner automatically.

You cannot unassign a runner from the owner project. Delete the runner instead.

## Create a project runner with a runner authentication token

Prerequisites:

- You must have the Maintainer role for the project.

You can create a project runner for GitLab Self-Managed or for GitLab.com. When you create a runner,
it is assigned a runner authentication token that you use to register it. The runner uses the token to
authenticate with GitLab when it picks up jobs from the job queue.

To create a project runner:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand the section.
1. Select.
1. Select the operating system where GitLab Runner is installed.
1. In the section, in the field, enter the job tags to specify jobs the runner can run.
   If there are no job tags for this runner, select.
1. Optional. In the field, add a description for the runner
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
