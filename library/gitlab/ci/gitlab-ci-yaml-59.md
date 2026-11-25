---
title: "CI/CD YAML syntax reference: services"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: services."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-58.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-60.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: services.

## services

Use services to specify any additional Docker images that your scripts require to run successfully. The [services image](https://docs.gitlab.com/services/_index.md) is linked
to the image specified in the image keyword.

Job configuration and default configuration does not merge together.
If the pipeline has default:services defined, and the job also has services,
the job configuration takes precedence and the default configuration is not used.

> [!warning]
> To enable inter-service networking, set FF_NETWORK_PER_BUILD to true.
> Without this flag, services may not work properly. For more information, see
> [feature flags](https://docs.gitlab.com/runner/configuration/feature-flags/)

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values: The name of the services image, including the registry path if needed, in one of these formats:

- <image-name> (Same as using <image-name> with the latest tag)
- <image-name>:<tag>
- <image-name>@<digest>

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file), but not for alias.
To customize alias dynamically, use [CI/CD inputs](by-subject/gitlab/ci/gitlab-ci-inputs.md) instead.

Example of services:

```yaml
default:
  image:
    name: ruby:2.6
    entrypoint: ["/bin/bash"]

  services:
    - name: my-postgres:11.7
      alias: db-postgres
      entrypoint: ["/usr/local/bin/db-postgres"]
      command: ["start"]

  before_script:
    - bundle install

test:
  script:
    - bundle exec rake spec
```

In this example, GitLab launches two containers for the job:

- A Ruby container that runs the script commands.
- A PostgreSQL container. The script commands in the Ruby container can connect to
  the PostgreSQL database at the db-postgres hostname.

Additional details:

- Using services at the top level, but not in the default section, is [deprecated](https://docs.gitlab.com/ci/deprecated_keywords.md#globally-defined-image-services-cache-before_script-after_script).

## services (cont. 1)

Related topics:

- [Available settings for services](https://docs.gitlab.com/services/_index.md#available-settings-for-services).
- [Define services in the .gitlab-ci.yml file](https://docs.gitlab.com/services/_index.md#define-services-in-the-gitlab-ciyml-file).
- [Run your CI/CD jobs in Docker containers](https://docs.gitlab.com/docker/using_docker_images.md).
- [Use Docker to build Docker images](https://docs.gitlab.com/docker/using_docker_build.md).

#### services:name

The full name of the image to use for the service.

Keyword type: Job keyword. You can use it only as part of a job or in the default section.

Supported values: The name of the service image, including the registry path if needed, in one of these formats:

- <image-name> (Same as using <image-name> with the latest tag)
- <image-name>:<tag>
- <image-name>@<digest>

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of services:name:

```yaml
services:
  - name: postgres:11.7
  - name: registry.example.com/my-org/custom-service:latest
```

Additional details:

- Use alias to define unique name aliases when using multiple identical service images, or when the service image name is long.
- When used with other service options like entrypoint, command, or variables, the name keyword is required.
- For more information, see [accessing the services](https://docs.gitlab.com/services/_index.md#accessing-the-services).

#### services:alias

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/421131) in GitLab Runner 17.9.

Additional aliases to access the service from the job's container.

Keyword type: Job keyword. You can use it only as part of a job or in the default section.

Supported values: A string with one or more aliases separated by spaces or commas.

Example of services:alias:

```yaml
services:
  - name: postgres:11.7
    alias: db,postgres,pg
  - name: mysql:latest
    alias: mysql-1
```

Additional details:
