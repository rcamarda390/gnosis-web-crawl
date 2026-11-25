---
title: "Environments: Limit the environment scope of a CI/CD variable"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Environments: Limit the environment scope of a CI/CD variable."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-environments.md
  - by-subject/gitlab/ci/gitlab-ci-environments-3.md
  - by-subject/gitlab/ci/gitlab-ci-environments-5.md
---

# Environments

> Source: https://docs.gitlab.com/ci/environments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Environments: Limit the environment scope of a CI/CD variable.

## Limit the environment scope of a CI/CD variable

By default, all [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md) are available to all jobs in a pipeline.
If a test tool in a job becomes compromised, the tool could attempt to retrieve all
CI/CD variables available to the job. To help mitigate this kind of supply chain attack,
you should limit the environment scope of sensitive variables to only the jobs that require them.

Limit the environment scope of a CI/CD variable by defining which environments it
can be available for. The default environment scope is the * wildcard, so any job
can access the variable.

You can use specific matching to select a particular environment. For example, set
the variable's environment scope to production to only allow jobs with an [environment](by-subject/gitlab/ci/gitlab-ci-yaml.md)
of production to access the variable.

You can also use wildcard matching (*) to select a particular environment group,
like all [review apps](https://docs.gitlab.com/review_apps/_index.md) with review/*.

For example, with these four environments:

- production
- staging
- review/feature-1
- review/feature-2

These environment scopes match as follows:

| ↓ Scope / Environment → | production | staging | review/feature-1 | review/feature-2 |
|:------------------------|:-------------|:----------|:-------------------|:-------------------|
| *                     | Match        | Match     | Match              | Match              |
| production            | Match        |           |                    |                    |
| staging               |              | Match     |                    |                    |
| review/*              |              |           | Match              | Match              |
| review/feature-1      |              |           | Match              |                    |

You should not use environment-scoped variables with [rules](by-subject/gitlab/ci/gitlab-ci-yaml.md)
or [include](by-subject/gitlab/ci/gitlab-ci-yaml.md). The variables might not be defined when
GitLab validates the pipeline configuration at pipeline creation.

## Search environments

- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/382108) in GitLab 17.4. Feature flag enable_environments_search_within_folder removed.

To search environments by name:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. In the search bar, enter your search term.
   - The length of your search term should be three or more characters.
   - Matching applies from the beginning of the environment name.
     - For example, devel matches the environment name development, but elop does not.
   - For environments with a folder name format, matching applies after the base folder name.
     - For example when the name is review/test-app, search term test matches review/test-app.
     - Also searching with the folder name prefixed like review/test matches review/test-app.

## Group similar environments

You can group environments into collapsible sections in the UI.

For example, if all of your environments start with the name review,
then in the UI, the environments are grouped under that heading:

Environments page with review environments grouped in a collapsible folder.

The following example shows how to start your environment names with review.
The $CI_COMMIT_REF_SLUG variable is populated with the branch name at runtime:

```yaml
deploy_review:
  stage: deploy
  script:
    - echo "Deploy a review app"
  environment:
    name: review/$CI_COMMIT_REF_SLUG
```

## Stopping an environment

Stopping an environment means its deployments are not accessible on the target server. You must stop
an environment before it can be deleted.

When using the on_stop action to stop an environment, the job runs if it's not [archived](https://docs.gitlab.com/administration/settings/continuous_integration.md#archive-pipelines).
