---
title: "CI/CD YAML syntax reference: environment (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: environment (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-27.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-29.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: environment (cont. 2).

## environment (cont. 2)

| Value | Description |
|:----------|:----------------|
| start   | Default value. Indicates that the job starts the environment. The deployment is created after the job starts. |
| prepare | Indicates that the job is only preparing the environment. It does not trigger deployments. [Read more about preparing environments](by-subject/gitlab/ci/gitlab-ci-environments.md). |
| stop    | Indicates that the job stops an environment. [Read more about stopping an environment](by-subject/gitlab/ci/gitlab-ci-environments.md). |
| verify  | Indicates that the job is only verifying the environment. It does not trigger deployments. [Read more about verifying environments](by-subject/gitlab/ci/gitlab-ci-environments.md). |
| access  | Indicates that the job is only accessing the environment. It does not trigger deployments. [Read more about accessing environments](by-subject/gitlab/ci/gitlab-ci-environments.md). |

Example of environment:action:

```yaml
stop_review_app:
  stage: deploy
  variables:
    GIT_STRATEGY: none
  script: make delete-app
  when: manual
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    action: stop
```

#### environment:auto_stop_in

- [Updated](https://gitlab.com/gitlab-org/gitlab/-/issues/437133) to support prepare, access, and verify environment actions in GitLab 17.7.

The auto_stop_in keyword specifies the lifetime of the environment. When an environment expires, GitLab
automatically stops it.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: A period of time written in natural language. For example,
these are all equivalent:

- 168 hours
- 7 days
- one week
- never

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of environment:auto_stop_in:

## environment (cont. 3)

```yaml
review_app:
  script: deploy-review-app
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    auto_stop_in: 1 day
```

When the environment for review_app is created, the environment's lifetime is set to 1 day.
Every time the review app is deployed, that lifetime is also reset to 1 day.

The auto_stop_in keyword can be used for all environment actions except stop.
Some actions can be used to reset the scheduled stop time for the environment. For more information, see
[Access an environment for preparation or verification purposes](by-subject/gitlab/ci/gitlab-ci-environments.md).

Related topics:

- [Environments auto-stop documentation](by-subject/gitlab/ci/gitlab-ci-environments.md).

#### environment:kubernetes

- agent keyword [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/467912) in GitLab 17.6.
- namespace and flux_resource_path keywords [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/500164) in GitLab 17.7.
- namespace and flux_resource_path keywords [deprecated](https://docs.gitlab.com/ci/deprecated_keywords.md) in GitLab 18.4.
- dashboard:namespace and dashboard:flux_resource_path keywords [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/515854) in GitLab 18.4.

Use the kubernetes keyword to configure the [dashboard for Kubernetes](https://docs.gitlab.com/environments/kubernetes_dashboard.md)
and [GitLab-managed Kubernetes resources](https://docs.gitlab.com/user/clusters/agent/managed_kubernetes_resources.md) for an environment.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:
