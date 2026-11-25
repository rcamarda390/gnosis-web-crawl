---
title: "Deployments: Archive old deployments"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments/deployments
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Deployments: Archive old deployments."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-environments-deployments.md
---

# Deployments

> Source: https://docs.gitlab.com/ci/environments/deployments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deployments: Archive old deployments.

## Archive old deployments

When a new deployment happens in your project,
GitLab creates a special Git-ref to the deployment.
Because these Git-refs are populated from the remote GitLab repository,
you might find that some Git operations, such as git fetch and git pull,
become slower as the number of deployments in your project increases.

To maintain the efficiency of your Git operations, GitLab keeps
only recent deployment refs (up to 50,000) and deletes the rest of the old deployment refs.
Archived deployments are still available, in the UI or by using the API, for auditing purposes.
Also, you can still fetch the deployed commit from the repository
by specifying the commit SHA (for example, git checkout <deployment-sha>), even after they're archived.

> [!note]
> GitLab preserves all commits as [keep-around refs](https://docs.gitlab.com/user/project/repository/repository_size.md#methods-to-reduce-repository-size)
> so that deployed commits are not garbage collected, even if they're not referenced by the deployment refs.

## Deployment rollback

When you roll back a deployment on a specific commit,
a new deployment is created. This deployment has its own unique job ID.
It points to the commit you're rolling back to.

For the rollback to succeed, the deployment process must be defined in
the job's script.

GitLab runs only the [deployment jobs](by-subject/gitlab/ci/gitlab-ci-jobs.md).
In cases where a previous job generates artifacts that must be regenerated
on deploy, you must manually run the necessary jobs from the pipelines page.
For example, if you use Terraform and your plan and apply commands are separated
into multiple jobs, you must manually run the jobs to deploy or roll back.

### Retry or roll back a deployment

If there is a problem with a deployment, you can retry it or roll it back.

To retry or roll back a deployment:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. Select the environment.
1. To the right of the deployment name:
   - To retry a deployment, select.
   - To roll back to a deployment, next to a previously successful deployment, select.

> [!note]
> If you have [prevented outdated deployment jobs](https://docs.gitlab.com/ci/environments/deployment_safety.md#prevent-outdated-deployment-jobs) in your project,
> the rollback buttons might be hidden or disabled.
> In this case, see [job retries for rollback deployments](https://docs.gitlab.com/ci/environments/deployment_safety.md#job-retries-for-rollback-deployments).

## Related topics

- [Environments](by-subject/gitlab/ci/gitlab-ci-environments.md)
- [Downstream pipelines for deployments](https://docs.gitlab.com/ci/pipelines/downstream_pipelines.md#downstream-pipelines-for-deployments)
- [Deploy to multiple environments with GitLab CI/CD (blog post)](https://about.gitlab.com/blog/ci-deployment-and-environments/)
- [Review apps](https://docs.gitlab.com/ci/review_apps/_index.md)
- [Track deployments of an external deployment tool](https://docs.gitlab.com/ci/environments/external_deployment_tools.md)

## Troubleshooting

When you work with deployments, you might encounter the following issues.

### Deployment refs are not found

GitLab deletes old deployment refs
to keep your Git repository performant.

If you have to restore archived Git-refs on GitLab Self-Managed, ask an administrator
to run the following command in the Rails console:

```ruby
Project.find_by_full_path(<your-project-full-path>).deployments.where(archived: true).each(&:create_ref)
```
