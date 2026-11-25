---
title: "CI/CD components: Avoid hard-coding instance or project-specific values"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/components
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD components: Avoid hard-coding instance or project-specific values."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-components.md
  - by-subject/gitlab/ci/gitlab-ci-components-5.md
  - by-subject/gitlab/ci/gitlab-ci-components-7.md
---

# CI/CD components

> Source: https://docs.gitlab.com/ci/components · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD components: Avoid hard-coding instance or project-specific values.

## Avoid hard-coding instance or project-specific values

When using another component in your component, use $CI_SERVER_FQDN
instead of your instance's Fully Qualified Domain Name (like gitlab.com).

When accessing the GitLab API in your component, use the $CI_API_V4_URL instead of the
full URL and path for your instance (like https://gitlab.com/api/v4).

These [predefined variables](https://docs.gitlab.com/variables/predefined_variables.md)
ensure that your component also works when used on another instance. For example,
you might use a GitLab.com component on a GitLab Self-Managed instance.

## Do not assume API resources are always public

Ensure that the component and its testing pipeline work also on GitLab Self-Managed.
Some API resources of public projects on GitLab.com can be accessed with unauthenticated requests.
However, on a GitLab Self-Managed instance, a component project might be mirrored as a private or internal project.

It's important that an access token can optionally be provided through inputs or variables to
authenticate requests on GitLab Self-Managed instances.

## Avoid using global keywords

Avoid using [global keywords](by-subject/gitlab/ci/gitlab-ci-yaml.md) in a component.
Using these keywords in a component affects all jobs in a pipeline, including jobs
directly defined in the main .gitlab-ci.yml or in other included components.

As an alternative to global keywords:

- Add the configuration directly to each job, even if it creates some duplication
  in the component configuration.
- Use the [extends](by-subject/gitlab/ci/gitlab-ci-yaml.md) keyword in the component, but use
  unique names that reduce the risk of naming conflicts when the component is merged
  into the configuration.

For example, avoid using the default global keyword:

```yaml
# Not recommended
default:
  image: ruby:3.0

rspec-1:
  script: bundle exec rspec dir1/

rspec-2:
  script: bundle exec rspec dir2/
```

Instead, you can:

- Add the configuration to each job explicitly:

  ```yaml
  rspec-1:
    image: ruby:3.0
    script: bundle exec rspec dir1/

  rspec-2:
    image: ruby:3.0
    script: bundle exec rspec dir2/
  ```

- Use extends to reuse configuration:

  ```yaml
  .rspec-image:
    image: ruby:3.0

  rspec-1:
    extends:
      - .rspec-image
    script: bundle exec rspec dir1/

  rspec-2:
    extends:
      - .rspec-image
    script: bundle exec rspec dir2/
  ```
