---
title: "Environments: Create a static environment"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Environments: Create a static environment."
relates_to: ["gitlab-ci-environments", "gitlab-ci-environments-3"]
---

# Environments

> Source: https://docs.gitlab.com/ci/environments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Environments: Create a static environment.

## Create a static environment

You can create a static environment in the UI or in your `.gitlab-ci.yml` file.

### In the UI

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

To create a static environment in the UI:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Operate** > **Environments**.
1. Select **Create an environment**.
1. Complete the fields.
1. Select **Save**.

### In your `.gitlab-ci.yml` file

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

To create a static environment, in your `.gitlab-ci.yml` file:

1. Define a job in the `deploy` stage.
1. In the job, define the environment `name` and `url`. If an
   environment of that name doesn't exist when the pipeline runs, it is created.

> [!note]
> Some characters cannot be used in environment names. For more information about the
> `environment` keywords, see the [`.gitlab-ci.yml` keyword reference](../yaml/_index.md#environment).

For example, to create an environment named `staging`, with URL `https://staging.example.com`:

```yaml
deploy_staging:
  stage: deploy
  script:
    - echo "Deploy to staging server"
  environment:
    name: staging
    url: https://staging.example.com
```

## Create a dynamic environment

To create a dynamic environment, you use [CI/CD variables](#cicd-variables) that are
unique to each pipeline.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

To create a dynamic environment, in your `.gitlab-ci.yml` file:

1. Define a job in the `deploy` stage.
1. In the job, define the following environment attributes:
   - `name`: Use a related CI/CD variable like `$CI_COMMIT_REF_SLUG`. Optionally, add a static
     prefix to the environment's name, which [groups in the UI](#group-similar-environments) all
     environments with the same prefix.
   - `url`: Optional. Prefix the hostname with a related CI/CD variable like `$CI_ENVIRONMENT_SLUG`.

> [!note]
> Some characters cannot be used in environment names. For more information about the
> `environment` keywords, see the [`.gitlab-ci.yml` keyword reference](../yaml/_index.md#environment).

In the following example, every time the `deploy_review_app` job runs the environment's name and
URL are defined using unique values.

```yaml
deploy_review_app:
  stage: deploy
  script: make deploy
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    url: https://$CI_ENVIRONMENT_SLUG.example.com
  rules:
    - if: $CI_COMMIT_BRANCH == "main"
      when: never
    - if: $CI_COMMIT_BRANCH
```

## Set a dynamic environment URL

Some external hosting platforms generate a random URL for each deployment, for example
`https://94dd65b.amazonaws.com/qa-lambda-1234567`. This makes it difficult to reference
the URL in the `.gitlab-ci.yml` file.

You can configure a deployment job to capture the generated URL as a dotenv variable and
pass it to `environment:url`. Specify [`artifacts:reports:dotenv`](../variables/dotenv_variables.md)
in your job. When the job finishes, GitLab parses the dotenv report and expands
`environment:url` with the variable value. The assigned URL is then visible in the UI.

You can also combine a static prefix with the variable, for example
`https://$DYNAMIC_ENVIRONMENT_URL`. If `DYNAMIC_ENVIRONMENT_URL` is `example.com`, the
result is `https://example.com`.

<i class="fa-youtube-play" aria-hidden="true"></i>
For an overview, see [set dynamic URLs after a job finished](https://www.youtube.com/watch?v=70jDXtOf4Ig).

In the following example a review app creates a new environment for each merge request:

- The `review` job is triggered by every push, and creates or updates an environment named
  `review/your-branch-name`. The environment URL is set to `$DYNAMIC_ENVIRONMENT_URL`.
- When the `review` job finishes, GitLab updates the `review/your-branch-name` environment's URL.
  It parses the `deploy.env` report, extracts the variables, and uses them to expand and set the `environment:url`.
