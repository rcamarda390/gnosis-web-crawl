---
title: "Deployments"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments/deployments
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Deployments."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-environments-deployments-2.md
---

# Deployments

> Source: https://docs.gitlab.com/ci/environments/deployments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deployments.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

When you deploy a version of your code to an environment, you create a deployment.
There is usually only one active deployment per environment.

GitLab:

- Provides a full history of deployments to each environment.
- Tracks your deployments, so you always know what is deployed on your
  servers.

If you have a deployment service like [Kubernetes](https://docs.gitlab.com/user/infrastructure/clusters/_index.md)
associated with your project, you can use it to assist with your deployments.

After a deployment is created, you can roll it out to users.

## Configure manual deployments

You can create a job that requires someone to manually start the deployment.
For example:

```yaml
deploy_prod:
  stage: deploy
  script:
    - echo "Deploy to production server"
  environment:
    name: production
    url: https://example.com
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
      when: manual
```

The when: manual action means the deploy_prod job does not run
automatically. A user with permission to deploy must start it.

You can start a manual deployment from a merge request, an environment, or a pipeline:

| Start from | Select | Use when |
|------------|--------|----------|
| Merge request | In the pipeline widget, next to <environment>, select. | You are already in the merge request. |
| Environment | On the environment page, in the deployment history, select , then select the job. | You know which environment to deploy to. |
| Pipeline or job | Next to the job, select . | You want to see the job in the context of its stage and the rest of the pipeline, or you already have the job open. |

## Track newly included merge requests per deployment

GitLab can track newly included merge requests per deployment.
When a deployment succeeds, the system calculates commit-diffs between the latest deployment and the previous deployment.
You can fetch tracking information with the [Deployment API](https://docs.gitlab.com/api/deployments.md#list-all-merge-requests-associated-with-a-deployment)
or view it in the post-merge pipeline on the [merge request](by-subject/gitlab/user/gitlab-user-project-merge-requests.md) page.

To enable tracking, configure your environment so that either:

- The [environment name](by-subject/gitlab/ci/gitlab-ci-yaml.md) doesn't use folders with / (long-lived or top-level environments).
- The [environment tier](by-subject/gitlab/ci/gitlab-ci-environments.md) is either production or staging.

  Here are some example configurations using the [environment keyword](by-subject/gitlab/ci/gitlab-ci-yaml.md) in .gitlab-ci.yml:

  ```yaml
  # Trackable
  environment: production
  environment: production/aws
  environment: development

  # Non Trackable
  environment: review/$CI_COMMIT_REF_SLUG
  environment: testing/aws
  ```

Configuration changes apply only to new deployments. Existing deployment records do not have merge requests linked or unlinked from them.

## Check out deployments locally

A reference in the Git repository is saved for each deployment, so
knowing the state of your current environments is only a git fetch away.

In your Git configuration, append the [remote "<your-remote>"] block with an extra
fetch line:

```plaintext
fetch = +refs/environments/*:refs/remotes/origin/environments/*
```
