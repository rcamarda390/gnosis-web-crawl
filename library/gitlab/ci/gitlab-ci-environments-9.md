---
title: "Environments: Environment incident management"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Environments: Environment incident management."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-environments.md
  - by-subject/gitlab/ci/gitlab-ci-environments-8.md
  - by-subject/gitlab/ci/gitlab-ci-environments-10.md
---

# Environments

> Source: https://docs.gitlab.com/ci/environments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Environments: Environment incident management.

## Environment incident management

Production environments can go down unexpectedly, including for reasons outside
of your control. For example, issues with external dependencies, infrastructure,
or human error can cause major issues with an environment. Things like:

- A dependent cloud service goes down.
- A 3rd party library is updated and it's not compatible with your application.
- Someone performs a DDoS attack to a vulnerable endpoint in your server.
- An operator misconfigures infrastructure.
- A bug is introduced into the production application code.

You can use [incident management](https://docs.gitlab.com/operations/incident_management/_index.md)
to get alerts when there are critical issues that need immediate attention.

## View the latest alerts for environments

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

If you [set up an alert integration](https://docs.gitlab.com/operations/incident_management/integrations.md#configuration),
alerts for environments are shown on the environments page. The alert with the highest
severity is shown, so you can identify which environments need immediate attention.

Environments page with a critical alert banner for the production environment.

When the issue that triggered the alert is resolved, it is removed and is no
longer visible on the environments page.

If the alert requires a [rollback](by-subject/gitlab/ci/gitlab-ci-environments-deployments.md), you can select the
deployment tab from the environment page and select which deployment to roll back to.

## Auto Rollback

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

In a typical Continuous Deployment workflow, the CI pipeline tests every commit before deploying to
production. However, problematic code can still make it to production. For example, inefficient code
that is logically correct can pass tests even though it causes severe performance degradation.
Operators and SREs monitor the system to catch these problems as soon as possible. If they find a
problematic deployment, they can roll back to a previous stable version.

GitLab Auto Rollback eases this workflow by automatically triggering a rollback when a
[critical alert](https://docs.gitlab.com/operations/incident_management/alerts.md)
is detected.
For GitLab to select the appropriate environment for the rollback, the alert should contain a gitlab_environment_name key with the name of the environment.
GitLab selects and redeploys the most recent successful deployment.

Limitations of GitLab Auto Rollback:

- The rollback is skipped if a deployment is running when the alert is detected.
- A rollback can happen only once in three minutes. If multiple alerts are detected at once, only
  one rollback is performed.

GitLab Auto Rollback is turned off by default. To turn it on:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Expand.
1. Select the checkbox for.
1. Select.

## Environment permissions

Depending on your role, you can interact with environments in public
and private projects.

### View environments

- In public projects, anyone can view a list of environments, including non-members.
- In private projects, you must have the Reporter, Developer, Maintainer, or Owner role to view a list of environments.

### Create and update environments

- You must have the Developer, Maintainer, or Owner role to create a new environment, or update an existing unprotected environment.
- For [Protected environments](https://docs.gitlab.com/ci/protected_environments.md), you must be in the list.

### Stop and delete environments

- You must have the Developer, Maintainer, or Owner role to stop or delete an unprotected environment.
- If an environment is protected and you don't have access to it, you cannot stop or delete the environment.

### Run deployment jobs in protected environments

If you can push or merge to the protected branch:

- You must have the Reporter, Developer, Maintainer, or Owner role.

If you can't push to the protected branch:

- You must be a part of a group with the Reporter role.

See [Deployment-only access to protected environments](https://docs.gitlab.com/ci/protected_environments.md#deployment-only-access-to-protected-environments).
