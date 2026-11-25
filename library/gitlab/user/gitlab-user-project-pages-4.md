---
title: "GitLab Pages: Delete a Deployment"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/pages
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Pages: Delete a Deployment."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-pages.md
  - by-subject/gitlab/user/gitlab-user-project-pages-3.md
---

# GitLab Pages

> Source: https://docs.gitlab.com/user/project/pages · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Pages: Delete a Deployment.

## Delete a Deployment

To delete a deployment:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Under, select any area on the deployment you wish to delete.
   The deployment details expand.
1. Select.

When you select, your deployment is stopped immediately.
Stopped deployments are deleted by a cron job running every 10 minutes.

To restore a stopped deployment that has not been deleted yet, see
Recover a stopped deployment.

## User-defined job names

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/232505) in GitLab 17.5 with a flag customizable_pages_job_name, disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169095) in GitLab 17.6. Feature flag customizable_pages_job_name removed.

To trigger a Pages deployment from any job, include the pages property in the
job definition. It can either be a Boolean set to true or a hash.

For example, using true:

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

If the pages property of a job named pages is set to false, no
deployment is triggered:

```yaml
pages:
  pages: false
```

> [!warning]
> If you have multiple Pages jobs in your pipeline with the same value for
> path_prefix, the last one to be completed is deployed with Pages.

## Parallel deployments

To create multiple deployments for your project at the same time, for example to
create review apps, view the documentation on [Parallel Deployments](https://docs.gitlab.com/user/project/parallel_deployments.md).
