---
title: "CI/CD YAML syntax reference: image (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: image (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-32.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-34.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: image (cont. 1).

## image (cont. 1)

```yaml
test-job:
  image:
    name: "registry.example.com/my/image:latest"
  script: echo "Hello world"
```

Related topics:

- [Run your CI/CD jobs in Docker containers](https://docs.gitlab.com/docker/using_docker_images.md).

#### image:entrypoint

Command or script to execute as the container's entry point.

When the Docker container is created, the entrypoint is translated to the Docker --entrypoint option.
The syntax is similar to the [Dockerfile ENTRYPOINT directive](https://docs.docker.com/reference/dockerfile/#entrypoint),
where each shell token is a separate string in the array.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- A string.

Example of image:entrypoint:

```yaml
test-job:
  image:
    name: super/sql:experimental
    entrypoint: [""]
  script: echo "Hello world"
```

Related topics:

- [Override the entrypoint of an image](https://docs.gitlab.com/docker/using_docker_images.md#override-the-entrypoint-of-an-image).

#### image:docker

Use image:docker to pass options to runners using the [Docker executor](https://docs.gitlab.com/runner/executors/docker/)
or the [Kubernetes executor](https://docs.gitlab.com/runner/executors/kubernetes/).
This keyword does not work with other executor types.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

A hash of options for the Docker executor, which can include:

- platform: Selects the architecture of the image to pull. When not specified,
  the default is the same platform as the host runner.
- user: Specify the username or UID to use when running the container.

Example of image:docker:

```yaml
arm-sql-job:
  script: echo "Run sql tests"
  image:
    name: super/sql:experimental
    docker:
      platform: arm64/v8
      user: dave
```

Additional details:

## image (cont. 2)

- image:docker:platform maps to the [docker pull --platform option](by-subject/docker-cli/general/docker-cli-image-pull.md).
- image:docker:user maps to the [docker run --user option](by-subject/docker-cli/general/docker-cli-container-run.md).
- With the Docker executor, to run an image built for a different architecture than
  the runner host, the host must have emulation support registered with binfmt_misc.
  For example, to [install QEMU emulators](https://docs.docker.com/build/building/multi-platform/#install-qemu-manually),
  run docker run --privileged --rm tonistiigi/binfmt --install all on the host.
  Without emulation support, the job fails with an exec format error message.
  In GitLab Runner 19.1 and earlier, a platform value that did not match the host could
  be silently ignored, and the container ran with the host architecture instead.

#### image:kubernetes

- [Introduced](https://gitlab.com/gitlab-org/gitlab-runner/-/issues/38451) in GitLab 18.0. Requires GitLab Runner 17.11 or later.
- user input option [introduced](https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/5469) in GitLab Runner 17.11.
- user input option [extended to support uid:gid format](https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/5540) in GitLab 18.0.

Use image:kubernetes to pass options to the GitLab Runner [Kubernetes executor](https://docs.gitlab.com/runner/executors/kubernetes/).
This keyword does not work with other executor types.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

A hash of options for the Kubernetes executor, which can include:

- user: Specify the username or UID to use when the container runs. You can also use it to set GID by using the UID:GID format.

Example of image:kubernetes with only UID:

```yaml
arm-sql-job:
  script: echo "Run sql tests"
  image:
    name: super/sql:experimental
    kubernetes:
      user: "1001"
```
