---
title: "CI/CD YAML syntax reference: services (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: services (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-59.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-61.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: services (cont. 2).

## services (cont. 2)

- Multiple aliases can be separated by spaces or commas.
- For more information, see [accessing the services](https://docs.gitlab.com/services/_index.md#accessing-the-services).
  and [using aliases as service container names for the Kubernetes executor](https://docs.gitlab.com/services/_index.md#using-aliases-as-service-container-names-for-the-kubernetes-executor).

#### services:docker

Use services:docker to pass options to the Docker executor of a GitLab Runner.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

A hash of options for the Docker executor, which can include:

- platform: Selects the architecture of the image to pull. When not specified,
  the default is the same platform as the host runner.
- user: Specify the username or UID to use when running the container.

Example of services:docker:

```yaml
arm-sql-job:
  script: echo "Run sql tests in service container"
  image: ruby:2.6
  services:
    - name: super/sql:experimental
      docker:
        platform: arm64/v8
        user: dave
```

Additional details:

- services:docker:platform maps to the [docker pull --platform option](by-subject/docker-cli/general/docker-cli-image-pull.md).
- services:docker:user maps to the [docker run --user option](by-subject/docker-cli/general/docker-cli-container-run.md).
- With the Docker executor, to run a service image built for a different architecture than
  the runner host, the host must have emulation support registered with binfmt_misc.
  For more information, see image:docker.

#### services:kubernetes

- [Introduced](https://gitlab.com/gitlab-org/gitlab-runner/-/issues/38451) in GitLab 18.0. Requires GitLab Runner 17.11 or later.
- user input option [introduced](https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/5469) in GitLab Runner 17.11.
- user input option [extended to support uid:gid format](https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/5540) in GitLab 18.0.

## services (cont. 3)

Use services:kubernetes to pass options to the GitLab Runner [Kubernetes executor](https://docs.gitlab.com/runner/executors/kubernetes/).

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

A hash of options for the Kubernetes executor, which can include:

- user: Specify the username or UID to use when the container runs. You can also use it to set GID by using the UID:GID format.

Example of services:kubernetes with only UID:

```yaml
arm-sql-job:
  script: echo "Run sql tests"
  image: ruby:2.6
  services:
    - name: super/sql:experimental
      kubernetes:
        user: "1001"
```

Example of services:kubernetes with both UID and GID:

```yaml
arm-sql-job:
  script: echo "Run sql tests"
  image: ruby:2.6
  services:
    - name: super/sql:experimental
      kubernetes:
        user: "1001:1001"
```

#### services:entrypoint

A command or script to execute as the container's entrypoint.

When the Docker container is created, the entrypoint is translated to the Docker --entrypoint option.
The syntax is similar to the [Dockerfile ENTRYPOINT directive](https://docs.docker.com/reference/dockerfile/#entrypoint),
where each shell token is a separate string in the array.

Keyword type: Job keyword. You can use it only as part of a job or in the default section.

Supported values: An array of strings representing the entrypoint command.

Example of services:entrypoint:

```yaml
services:
  - name: my-postgres:11.7
    entrypoint: ["/usr/local/bin/db-postgres"]
```

#### services:command

Command or script that should be used as the container's command.

It's translated to arguments passed to Docker after the image's name. The syntax is similar to the
[Dockerfile CMD](https://docs.docker.com/reference/dockerfile/#cmd) directive,
where each shell token is a separate string in the array.

Keyword type: Job keyword. You can use it only as part of a job or in the default section.
