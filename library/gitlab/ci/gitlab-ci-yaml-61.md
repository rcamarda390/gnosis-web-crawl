---
title: "CI/CD YAML syntax reference: services (cont. 4)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: services (cont. 4)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-60.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-62.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: services (cont. 4).

## services (cont. 4)

Supported values: An array of strings representing the command.

Example of services:command:

```yaml
services:
  - name: super/sql:latest
    command: ["/usr/bin/super-sql", "run"]
```

#### services:variables

Additional environment variables that are passed exclusively to the service.
Service variables are passed exclusively to the service container and are not available to the job container.

The syntax is the same as [job variables](by-subject/gitlab/ci/gitlab-ci-variables.md).

Keyword type: Job keyword. You can use it only as part of a job or in the default section.

Supported values: A hash of environment variable names and values.

Example of services:variables:

```yaml
services:
  - name: postgres:11.7
    alias: db
    variables:
      POSTGRES_DB: "my_custom_db"
      POSTGRES_USER: "postgres"
      POSTGRES_PASSWORD: "example"
      PGDATA: "/var/lib/postgresql/data"
```

Additional details:

- Service variables cannot reference themselves, they do not support variable expansion or interpolation.
- Variables defined at the job or pipeline level are automatically passed to services. See [passing CI/CD variables to services](https://docs.gitlab.com/services/_index.md#passing-cicd-variables-to-services) for more information.
- Service variables are only available to the specific service they are defined for.

#### services:pull_policy

The pull policy that the runner uses to fetch the Docker image.

Keyword type: Job keyword. You can use it only as part of a job or in the default section.

Supported values:

- A single pull policy, or multiple pull policies in an array.
  Can be always, if-not-present, or never.

Examples of services:pull_policy:

```yaml
job1:
  script: echo "A single pull policy."
  services:
    - name: postgres:11.6
      pull_policy: if-not-present

job2:
  script: echo "Multiple pull policies."
  services:
    - name: postgres:11.6
      pull_policy: [always, if-not-present]
```

Additional details:

## services (cont. 5)

- If the runner does not support the defined pull policy, the job fails with an error similar to:
  ERROR: Job failed (system failure): the configured PullPolicies ([always]) are not allowed by AllowedPullPolicies ([never]).

Related topics:

- [Run your CI/CD jobs in Docker containers](https://docs.gitlab.com/docker/using_docker_images.md).
- [Configure how runners pull images](https://docs.gitlab.com/runner/executors/docker/#configure-how-runners-pull-images).
- [Set multiple pull policies](https://docs.gitlab.com/runner/executors/docker/#set-multiple-pull-policies).
