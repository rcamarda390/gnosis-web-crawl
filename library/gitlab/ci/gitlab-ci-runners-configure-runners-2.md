---
title: "Configuring runners: Ensuring after_script execution"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/runners/configure_runners
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Configuring runners: Ensuring after_script execution."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md
  - by-subject/gitlab/ci/gitlab-ci-runners-configure-runners-3.md
---

# Configuring runners

> Source: https://docs.gitlab.com/ci/runners/configure_runners · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring runners: Ensuring after_script execution.

## Ensuring after_script execution

For after_script to run successfully, the total of RUNNER_SCRIPT_TIMEOUT +
RUNNER_AFTER_SCRIPT_TIMEOUT must not exceed the job's configured timeout.

The following example shows how to configure timeouts to ensure after_script runs even when the main script times out:

```yaml
job-with-script-timeouts:
  timeout: 5m
  variables:
    RUNNER_SCRIPT_TIMEOUT: 1m
    RUNNER_AFTER_SCRIPT_TIMEOUT: 1m
  script:
    - echo "Starting build..."
    - sleep 120 # Wait 2 minutes to trigger timeout. Script aborts after 1 minute due to RUNNER_SCRIPT_TIMEOUT.
    - echo "Build finished."
  after_script:
    - echo "Starting Clean-up..."
    - sleep 15 # Wait just a few seconds. Runs successfully because it's within RUNNER_AFTER_SCRIPT_TIMEOUT.
    - echo "Clean-up finished."
```

The script is canceled by RUNNER_SCRIPT_TIMEOUT, but the after_script runs successfully because it takes 15 seconds,
which is less than both RUNNER_AFTER_SCRIPT_TIMEOUT and the job's timeout value.

## Protecting sensitive information

The security risks are greater when using instance runners as they are available by default to all groups and projects in a GitLab instance.
The runner executor and file system configuration affect security. Users with access to the runner host environment can view the code that the runner executed and the runner authentication.
For example, users with access to the runner authentication token can clone
a runner and submit false jobs in a vector attack. For more information, see [Security Considerations](https://docs.gitlab.com/runner/security/).

## Configuring long polling

To reduce job queueing times and load on your GitLab server, configure [long polling](https://docs.gitlab.com/ci/runners/long_polling.md).

## Using instance runners in forked projects

When a project is forked, the job settings related to jobs are copied. If you have instance runners
configured for a project and a user forks that project, the instance runners serve jobs of this project.

Due to a [known issue](https://gitlab.com/gitlab-org/gitlab/-/issues/364303), if the runner settings
of the forked project do not match the new project namespace, the following message displays:
An error occurred while forking the project. Please try again..

To work around this issue, ensure that the instance runner settings are consistent in the forked project and the new namespace.

- If instance runners are enabled on the forked project, then this should also be enabled on the new namespace.
- If instance runners are disabled on the forked project, then this should also be disabled on the new namespace.

## Reset the runner registration token for a project (deprecated)

> [!warning]
> The option to pass runner registration tokens and support for certain configuration arguments is considered legacy
> and is not recommended.
> Use the [runner creation workflow](https://docs.gitlab.com/runner/register/#register-with-a-runner-authentication-token)
> to generate an authentication token to register runners. This process provides full
> traceability of runner ownership and enhances your runner fleet's security.
> For more information, see
> [Migrating to the new runner registration workflow](https://docs.gitlab.com/ci/runners/new_creation_workflow.md).

If you think that a registration token for a project was revealed, you should
reset it. A registration token can be used to register another runner for the project.
That new runner may then be used to obtain the values of secret variables or to clone project code.

To reset the registration token:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. To the right of, select the vertical ellipsis .
1. Select.
1. Select.

After you reset the registration token, it is no longer valid and does not register
any new runners to the project. You should also update the registration token in tools
you use to provision and register new values.
