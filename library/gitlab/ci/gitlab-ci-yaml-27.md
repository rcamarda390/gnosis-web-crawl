---
title: "CI/CD YAML syntax reference: environment"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: environment."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-26.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-28.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: environment.

## environment

Use environment to define the [environment](by-subject/gitlab/ci/gitlab-ci-environments.md) that a job deploys to.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: The name of the environment the job deploys to, in one of these
formats:

- Plain text, including letters, digits, spaces, and these characters: -, _, /, $, {, }.
- CI/CD variables, including predefined, project, group, instance, or variables defined in the
  .gitlab-ci.yml file. You can't use variables defined in a script section.

Example of environment:

```yaml
deploy to production:
  stage: deploy
  script: git push production HEAD:main
  environment: production
```

Additional details:

- If you specify an environment and no environment with that name exists, an environment is
  created.

#### environment:name

Set a name for an [environment](by-subject/gitlab/ci/gitlab-ci-environments.md).

Common environment names are qa, staging, and production, but you can use any name.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: The name of the environment the job deploys to, in one of these
formats:

- Plain text, including letters, digits, spaces, and these characters: -, _, /, $, {, }.
- [CI/CD variables](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file),
  including predefined, project, group, instance, or variables defined in the
  .gitlab-ci.yml file. You can't use variables defined in a script section.

Example of environment:name:

```yaml
deploy to production:
  stage: deploy
  script: git push production HEAD:main
  environment:
    name: production
```

#### environment:url

Set a URL for an [environment](by-subject/gitlab/ci/gitlab-ci-environments.md).

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: A single URL, in one of these formats:

## environment (cont. 1)

- Plain text, like https://prod.example.com.
- [CI/CD variables](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file),
  including predefined, project, group, instance, or variables defined in the
  .gitlab-ci.yml file. You can't use variables defined in a script section.

Example of environment:url:

```yaml
deploy to production:
  stage: deploy
  script: git push production HEAD:main
  environment:
    name: production
    url: https://prod.example.com
```

Additional details:

- After the job completes, you can access the URL by selecting a button in the merge request,
  environment, or deployment pages.

#### environment:on_stop

Closing (stopping) environments can be achieved with the on_stop keyword
defined under environment. It declares a different job that runs to close the
environment.

Keyword type: Job keyword. You can use it only as part of a job.

Additional details:

- See environment:action for more details and an example.

#### environment:action

Use the action keyword to specify how the job interacts with the environment.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: One of the following keywords:
