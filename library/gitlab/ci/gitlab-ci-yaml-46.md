---
title: "CI/CD YAML syntax reference: release (cont. 3)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: release (cont. 3)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-45.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-47.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: release (cont. 3).

## release (cont. 3)

Additional details:

- The description is evaluated by the shell that runs glab.
  You can use CI/CD variables to define the description, but some shells
  [use different syntax](https://docs.gitlab.com/variables/job_scripts.md)
  to reference variables. Similarly, some shells might require special characters
  to be escaped. For example, backticks (  ) might need to be escaped with a backslash ( \ `).

#### release:ref

The ref for the release, if the release: tag_name doesn't exist yet.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- A commit SHA, another tag name, or a branch name.

#### release:milestones

The title of each milestone the release is associated with.

#### release:released_at

The date and time when the release is ready.

Supported values:

- A date enclosed in quotes and expressed in ISO 8601 format.

Example of release:released_at:

```yaml
released_at: '2021-03-15T08:00:00Z'
```

Additional details:

- If it is not defined, the current date and time is used.

#### release:assets:links

Use release:assets:links to include [asset links](https://docs.gitlab.com/user/project/releases/release_fields.md#release-assets) in the release.

Example of release:assets:links:

```yaml
assets:
  links:
    - name: 'asset1'
      url: 'https://example.com/assets/1'
    - name: 'asset2'
      url: 'https://example.com/assets/2'
      filepath: '/pretty/url/1' # optional
      link_type: 'other' # optional
```

## resource_group

Use resource_group to create a [resource group](https://docs.gitlab.com/resource_groups/_index.md) that
ensures a job is mutually exclusive across different pipelines for the same project.

For example, if multiple jobs that belong to the same resource group are queued simultaneously,
only one of the jobs starts. The other jobs wait until the resource_group is free.

Resource groups behave similar to semaphores in other programming languages.

You can choose a [process mode](https://docs.gitlab.com/resource_groups/_index.md#process-modes) to strategically control the job concurrency for your deployment preferences. The default process mode is unordered. To change the process mode of a resource group, use the [API](https://docs.gitlab.com/api/resource_groups.md#update-a-resource-group) to send a request to edit an existing resource group.

You can define multiple resource groups per environment. For example,
when deploying to physical devices, you might have multiple physical devices. Each device
can be deployed to, but only one deployment can occur per device at any given time.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- Only letters, digits, -, _, /, $, {, }, ., and spaces.
  It can't start or end with /. CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of resource_group:

```yaml
deploy-to-production:
  script: deploy
  resource_group: production
```

In this example, two deploy-to-production jobs in two separate pipelines can never run at the same time. As a result,
you can ensure that concurrent deployments never happen to the production environment.

Related topics:

- [Pipeline-level concurrency control with cross-project/parent-child pipelines](https://docs.gitlab.com/resource_groups/_index.md#pipeline-level-concurrency-control-with-cross-projectparent-child-pipelines).
