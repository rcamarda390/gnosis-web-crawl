---
title: "Environments: Error: job would create an environment with an invalid parameter"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/environments
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Environments: Error: job would create an environment with an invalid parameter."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-environments.md
  - by-subject/gitlab/ci/gitlab-ci-environments-10.md
---

# Environments

> Source: https://docs.gitlab.com/ci/environments · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Environments: Error: job would create an environment with an invalid parameter.

## Error: job would create an environment with an invalid parameter

If your project is configured to create a dynamic environment,
you might encounter this error in a deployment job because the dynamically generated parameter can't be used for creating an environment:

```plaintext
This job could not be executed because it would create an environment with an invalid parameter.
```

For example, your project has the following .gitlab-ci.yml:

```yaml
deploy:
  script: echo
  environment: production/$ENVIRONMENT
```

Because the $ENVIRONMENT variable does not exist in the pipeline, GitLab tries to
create an environment with a name production/, which is invalid in
[the environment name constraint](by-subject/gitlab/ci/gitlab-ci-yaml.md).

To fix this, use one of the following solutions:

- Remove environment keyword from the deployment job. GitLab has already been
  ignoring the invalid keyword, therefore your deployment pipelines stay intact
  even after the keyword removal.
- Ensure the variable exists in the pipeline. Review the
  [limitation on supported variables](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).
- If you have environment:deployment_tier in your .gitlab-ci.yml, ensure the value is one of the
  supported tiers: production, staging, testing, development, or other.

#### If you get this error on review apps

For example, if you have the following in your .gitlab-ci.yml:

```yaml
review:
  script: deploy review app
  environment: review/$CI_COMMIT_REF_NAME
```

When you create a new merge request with a branch name bug-fix!,
the review job tries to create an environment with review/bug-fix!.
However, the ! is an invalid character for environments, so the
deployment job fails because it was about to run without an environment.

To fix this, use one of the following solutions:

## Error: job would create an environment with an invalid parameter (cont. 1)

- Re-create your feature branch without the invalid characters,
  such as bug-fix.
- Replace the CI_COMMIT_REF_NAME
  [predefined variable](https://docs.gitlab.com/variables/predefined_variables.md) with
  CI_COMMIT_REF_SLUG which strips any invalid characters:

  ```yaml
  review:
    script: deploy review app
    environment: review/$CI_COMMIT_REF_SLUG
  ```
