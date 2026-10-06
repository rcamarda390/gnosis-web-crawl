---
title: "GitLab Pages: Recover a stopped deployment"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/pages
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Pages: Recover a stopped deployment."
relates_to: ["gitlab-user-project-pages", "gitlab-user-project-pages-3"]
---

# GitLab Pages

> Source: https://docs.gitlab.com/user/project/pages · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Pages: Recover a stopped deployment.

## Recover a stopped deployment

Prerequisites:

- You must have the Maintainer or Owner role for the project.

To recover a stopped deployment that has not yet been deleted:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Deploy** > **Pages**.
1. Near **Deployments** turn on the **Include stopped deployments** toggle.
   If your deployment has not been deleted yet, it should be included in the
   list.
1. Expand the deployment you want to recover and select **Restore**.

## Delete a Deployment

To delete a deployment:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Deploy** > **Pages**.
1. Under **Deployments**, select any area on the deployment you wish to delete.
   The deployment details expand.
1. Select **Delete**.

When you select **Delete**, your deployment is stopped immediately.
Stopped deployments are deleted by a cron job running every 10 minutes.

To restore a stopped deployment that has not been deleted yet, see
[Recover a stopped deployment](#recover-a-stopped-deployment).

## User-defined job names

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/232505) in GitLab 17.5 with a flag `customizable_pages_job_name`, disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169095) in GitLab 17.6. Feature flag `customizable_pages_job_name` removed.

{{< /history >}}

To trigger a Pages deployment from any job, include the `pages` property in the
job definition. It can either be a Boolean set to `true` or a hash.

For example, using `true`:

```yaml
deploy-my-pages-site:
  stage: deploy
  script:
    - npm run build
  pages: true  # specifies that this is a Pages job and publishes the default public directory
```

For example, using a hash:

```yaml
deploy-pages-review-app:
  stage: deploy
  script:
    - npm run build
  pages:  # specifies that this is a Pages job and publishes the default public directory
    path_prefix: '_staging'
```

If the `pages` property of a job named `pages` is set to `false`, no
deployment is triggered:

```yaml
pages:
  pages: false
```

> [!warning]
> If you have multiple Pages jobs in your pipeline with the same value for
> `path_prefix`, the last one to be completed is deployed with Pages.

## Parallel deployments

To create multiple deployments for your project at the same time, for example to
create review apps, view the documentation on [Parallel Deployments](parallel_deployments.md).
