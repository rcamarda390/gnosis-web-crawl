---
title: "Environments: Web terminals (deprecated)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Environments: Web terminals (deprecated)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-environments.md
  - by-subject/gitlab/ci/gitlab-ci-environments-9.md
  - by-subject/gitlab/ci/gitlab-ci-environments-11.md
---

# Environments

> Source: https://docs.gitlab.com/ci/environments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Environments: Web terminals (deprecated).

## Web terminals (deprecated)

> [!warning]
> This feature was [deprecated](https://gitlab.com/groups/gitlab-org/configure/-/work_items/8) in GitLab 14.5.

If you deploy to your environments with the help of a deployment service (for example,
the [Kubernetes integration](https://docs.gitlab.com/user/infrastructure/clusters/_index.md)), GitLab can open
a terminal session to your environment. You can then debug issues without leaving your web browser.

The Web terminal is a container-based deployment, which often lacks basic tools (like an editor),
and can be stopped or restarted at any time. If this happens, you lose all your
changes. Treat the Web terminal as a debugging tool, not a comprehensive online IDE.

Web terminals:

- Are available to project Maintainers and Owners only.
- Must [be enabled](https://docs.gitlab.com/administration/integration/terminal.md).

In the UI, to view the Web terminal, either:

- Next to the environment, select > :

The Terminal button in the Actions dropdown list on the Environments page.

- On the page for a specific environment, on the right, select Terminal .

Select the button to establish the terminal session.
It works like any other terminal. You're in the container created
by your deployment so you can:

- Run shell commands and get responses in real time.
- Check the logs.
- Try out configuration or code tweaks.

You can open multiple terminals to the same environment. They each get their own shell
session and even a multiplexer like screen or tmux.

## Related topics

- [Dashboard for Kubernetes](https://docs.gitlab.com/ci/kubernetes_dashboard.md)
- [Deployments](by-subject/gitlab/ci/gitlab-ci-environments-deployments.md)
- [Protected environments](https://docs.gitlab.com/ci/protected_environments.md)
- [Environments Dashboard](https://docs.gitlab.com/ci/environments_dashboard.md)
- [Deployment safety](https://docs.gitlab.com/ci/deployment_safety.md#restrict-write-access-to-a-critical-environment)

## The job with action: stop doesn't run

In some cases, environments do not stop despite an on_stop job being configured. This happens when the job
with the action: stop is not in a runnable state due to its stages: or needs: configuration.

For example:

- The environment might start in a stage that also has a job that failed.
  Then the jobs in later stages don't start. If the job with the action: stop
  for the environment is also in a later stage, it can't start and the environment isn't deleted.
- The job with the action: stop might have a dependency on a job that has not yet completed.

To ensure the action: stop can always run when needed, you can:

- Put both jobs in the same stage:

  ```yaml
  stages:
    - build
    - test
    - deploy

  ...

  deploy_review:
    stage: deploy
    environment:
      name: review/$CI_COMMIT_REF_SLUG
      url: https://$CI_ENVIRONMENT_SLUG.example.com
      on_stop: stop_review

  stop_review:
    stage: deploy
    environment:
      name: review/$CI_COMMIT_REF_SLUG
      action: stop
    when: manual
  ```

- Add a [needs](by-subject/gitlab/ci/gitlab-ci-yaml.md) entry to the action: stop job so the
  job can start out of stage order:

  ```yaml
  stages:
    - build
    - test
    - deploy
    - cleanup

  ...

  deploy_review:
    stage: deploy
    environment:
      name: review/$CI_COMMIT_REF_SLUG
      url: https://$CI_ENVIRONMENT_SLUG.example.com
      on_stop: stop_review

  stop_review:
    stage: cleanup
    needs:
      - deploy_review
    environment:
      name: review/$CI_COMMIT_REF_SLUG
      action: stop
    when: manual
  ```
