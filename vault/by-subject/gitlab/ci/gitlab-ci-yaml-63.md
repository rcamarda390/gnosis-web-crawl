---
title: "CI/CD YAML syntax reference: `services` (cont. 3)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `services` (cont. 3)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-62", "gitlab-ci-yaml-64"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `services` (cont. 3).

## `services` (cont. 3)

- [Introduced](https://gitlab.com/gitlab-org/gitlab-runner/-/issues/38451) in GitLab 18.0. Requires GitLab Runner 17.11 or later.
- `user` input option [introduced](https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/5469) in GitLab Runner 17.11.
- `user` input option [extended to support `uid:gid` format](https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/5540) in GitLab 18.0.

{{< /history >}}

Use `services:kubernetes` to pass options to the GitLab Runner [Kubernetes executor](https://docs.gitlab.com/runner/executors/kubernetes/).

**Keyword type**: Job keyword. You can use it only as part of a job or in the
[`default` section](#default).

**Supported values**:

A hash of options for the Kubernetes executor, which can include:

- `user`: Specify the username or UID to use when the container runs. You can also use it to set GID by using the `UID:GID` format.

**Example of `services:kubernetes` with only UID**:

```yaml
arm-sql-job:
  script: echo "Run sql tests"
  image: ruby:2.6
  services:
    - name: super/sql:experimental
      kubernetes:
        user: "1001"
```

**Example of `services:kubernetes` with both UID and GID**:

```yaml
arm-sql-job:
  script: echo "Run sql tests"
  image: ruby:2.6
  services:
    - name: super/sql:experimental
      kubernetes:
        user: "1001:1001"
```

---

#### `services:entrypoint`

A command or script to execute as the container's entrypoint.

When the Docker container is created, the `entrypoint` is translated to the Docker `--entrypoint` option.
The syntax is similar to the [Dockerfile `ENTRYPOINT` directive](https://docs.docker.com/reference/dockerfile/#entrypoint),
where each shell token is a separate string in the array.

**Keyword type**: Job keyword. You can use it only as part of a job or in the [`default` section](#default).

**Supported values**: An array of strings representing the entrypoint command.

**Example of `services:entrypoint`**:

## `services` (cont. 4)

```yaml
services:
  - name: my-postgres:11.7
    entrypoint: ["/usr/local/bin/db-postgres"]
```

---

#### `services:command`

Command or script that should be used as the container's command.

It's translated to arguments passed to Docker after the image's name. The syntax is similar to the
[Dockerfile `CMD`](https://docs.docker.com/reference/dockerfile/#cmd) directive,
where each shell token is a separate string in the array.

**Keyword type**: Job keyword. You can use it only as part of a job or in the [`default` section](#default).

**Supported values**: An array of strings representing the command.

**Example of `services:command`**:

```yaml
services:
  - name: super/sql:latest
    command: ["/usr/bin/super-sql", "run"]
```

---

#### `services:variables`

Additional environment variables that are passed exclusively to the service.
Service variables are passed exclusively to the service container and are not available to the job container.

The syntax is the same as [job variables](../variables/_index.md).

**Keyword type**: Job keyword. You can use it only as part of a job or in the [`default` section](#default).

**Supported values**: A hash of environment variable names and values.

**Example of `services:variables`**:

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

**Additional details**:

- Service variables cannot reference themselves, they do not support variable expansion or interpolation.
- Variables defined at the job or pipeline level are automatically passed to services. See [passing CI/CD variables to services](../services/_index.md#passing-cicd-variables-to-services) for more information.
- Service variables are only available to the specific service they are defined for.

---

#### `services:pull_policy`

The pull policy that the runner uses to fetch the Docker image.
