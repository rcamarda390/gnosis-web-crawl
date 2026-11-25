---
title: "Get started with GitLab Runner"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/get_started/get_started_runner
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Get started with GitLab Runner."
relates_to:
  - by-subject/gitlab/user/gitlab-user-get-started-get-started-runner-2.md
---

# Get started with GitLab Runner

> Source: https://docs.gitlab.com/user/get_started/get_started_runner · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Get started with GitLab Runner.

GitLab Runner administration encompasses the complete lifecycle of managing your CI/CD job execution infrastructure:

- Deploying and registering runners
- Configuring executors for specific workloads
- Scaling capacity to match organizational growth

The process of administering runners is part of a larger workflow:

GitLab workflow of Plan, Create, Verify (including managing runners), Secure, Release, and Monitor.

You manage runner access through scopes and tags, monitor performance, and maintain the runner fleet.

## Step 1: Install runners

Install GitLab Runner to create the application that executes CI/CD jobs.

Installation involves downloading and setting up GitLab Runner on your target infrastructure.
The installation process varies depending on the target operating system. GitLab provides binaries
and installation instructions for Linux, Windows, macOS, and z/OS. Choose your installation method
based on your platform and requirements.

For more information, see [install GitLab Runner](https://docs.gitlab.com/runner/install/).

## Step 2: Register runners

Register your runners to establish authenticated communication between your
GitLab instance and the machine where GitLab Runner is installed.
Registration connects individual runners to your GitLab instance using authentication tokens.
During registration, you specify the runner's scope, executor type, and other configuration
parameters that determine how the runner operates.

Before you register a runner, you should determine if you want to limit it to a specific GitLab group or project.
You can configure self-managed runners with different access scopes during registration to determine which projects they're available for:

- Instance runners: Available to all projects on your GitLab instance
- Group runners: Available to all projects in a specific group and its subgroups
- Project runners: Available only to a specific project

When you register a runner, add tags to it
to route jobs to appropriate runners. Assign meaningful tags and reference them
in your .gitlab-ci.yml files to ensure jobs run on runners with the required capabilities.

When a CI/CD job runs, it knows which runner to use by looking at the assigned tags.
Tags are the only way to filter the list of available runners for a job.

For more information, see:

- [Register a runner](https://docs.gitlab.com/runner/register/)
- [Migrate to the new runner registration workflow](https://docs.gitlab.com/ci/runners/new_creation_workflow.md)
- [Instance runners](by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md)
- [Group runners](by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md)
- [Project runners](by-subject/gitlab/ci/gitlab-ci-runners-runners-scope.md)
- [Tags](by-subject/gitlab/ci/gitlab-ci-yaml.md)

## Step 3: Choose executors

GitLab Runner executors are the different environments and methods that GitLab Runner can use to execute CI/CD jobs.
They determine how and where your pipeline jobs actually run. Proper configuration ensures jobs run in appropriate
environments with correct security boundaries.

When you register a runner, you must choose an executor.
GitLab Runner uses an executor system to determine where and how jobs run.
An executor determines the environment each job runs in.
Select executors that match your infrastructure and job requirements.

For example:

- If you want your CI/CD job to run PowerShell commands, you might install GitLab
  Runner on a Windows server and then register a runner that uses the shell executor.
- If you want your CI/CD job to run commands in a custom Docker container,
  you might install GitLab Runner on a Linux server and register a runner that uses
  the Docker executor.

These examples are only a couple of possible configurations. You can install GitLab Runner
on a virtual machine and have it use another virtual machine as an executor.

For more information, see [executors](https://docs.gitlab.com/runner/executors/).
