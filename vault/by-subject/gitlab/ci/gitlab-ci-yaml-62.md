---
title: "CI/CD YAML syntax reference: `services` (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `services` (cont. 1)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-61", "gitlab-ci-yaml-63"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `services` (cont. 1).

## `services` (cont. 1)

- Using `services` at the top level, but not in the `default` section, is [deprecated](deprecated_keywords.md#globally-defined-image-services-cache-before_script-after_script).

**Related topics**:

- [Available settings for `services`](../services/_index.md#available-settings-for-services).
- [Define `services` in the `.gitlab-ci.yml` file](../services/_index.md#define-services-in-the-gitlab-ciyml-file).
- [Run your CI/CD jobs in Docker containers](../docker/using_docker_images.md).
- [Use Docker to build Docker images](../docker/using_docker_build.md).

---

#### `services:name`

The full name of the image to use for the service.

**Keyword type**: Job keyword. You can use it only as part of a job or in the [`default` section](#default).

**Supported values**: The name of the service image, including the registry path if needed, in one of these formats:

- `<image-name>` (Same as using `<image-name>` with the `latest` tag)
- `<image-name>:<tag>`
- `<image-name>@<digest>`

CI/CD variables [are supported](../variables/where_variables_can_be_used.md#gitlab-ciyml-file).

**Example of `services:name`**:

```yaml
services:
  - name: postgres:11.7
  - name: registry.example.com/my-org/custom-service:latest
```

**Additional details**:

- Use [`alias`](#servicesalias) to define unique name aliases when using multiple identical service images, or when the service image name is long.
- When used with other service options like `entrypoint`, `command`, or `variables`, the `name` keyword is required.
- For more information, see [accessing the services](../services/_index.md#accessing-the-services).

---

#### `services:alias`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/421131) in GitLab Runner 17.9.

{{< /history >}}

Additional aliases to access the service from the job's container.

**Keyword type**: Job keyword. You can use it only as part of a job or in the [`default` section](#default).

## `services` (cont. 2)

**Supported values**: A string with one or more aliases separated by spaces or commas.

**Example of `services:alias`**:

```yaml
services:
  - name: postgres:11.7
    alias: db,postgres,pg
  - name: mysql:latest
    alias: mysql-1
```

**Additional details**:

- Multiple aliases can be separated by spaces or commas.
- For more information, see [accessing the services](../services/_index.md#accessing-the-services).
  and [using aliases as service container names for the Kubernetes executor](../services/_index.md#using-aliases-as-service-container-names-for-the-kubernetes-executor).

---

#### `services:docker`

Use `services:docker` to pass options to the Docker executor of a GitLab Runner.

**Keyword type**: Job keyword. You can use it only as part of a job or in the
[`default` section](#default).

**Supported values**:

A hash of options for the Docker executor, which can include:

- `platform`: Selects the architecture of the image to pull. When not specified,
  the default is the same platform as the host runner.
- `user`: Specify the username or UID to use when running the container.

**Example of `services:docker`**:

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

**Additional details**:

- `services:docker:platform` maps to the [`docker pull --platform` option](https://docs.docker.com/reference/cli/docker/image/pull/#options).
- `services:docker:user` maps to the [`docker run --user` option](https://docs.docker.com/reference/cli/docker/container/run/#options).
- With the Docker executor, to run a service image built for a different architecture than
  the runner host, the host must have emulation support registered with `binfmt_misc`.
  For more information, see [`image:docker`](#imagedocker).

---

#### `services:kubernetes`

{{< history >}}
