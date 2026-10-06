---
title: "CI/CD YAML syntax reference: `environment` (cont. 3)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `environment` (cont. 3)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-28", "gitlab-ci-yaml-30"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `environment` (cont. 3).

## `environment` (cont. 3)

**Example of `environment:auto_stop_in`**:

```yaml
review_app:
  script: deploy-review-app
  environment:
    name: review/$CI_COMMIT_REF_SLUG
    auto_stop_in: 1 day
```

When the environment for `review_app` is created, the environment's lifetime is set to `1 day`.
Every time the review app is deployed, that lifetime is also reset to `1 day`.

The `auto_stop_in` keyword can be used for all [environment actions](#environmentaction) except `stop`.
Some actions can be used to reset the scheduled stop time for the environment. For more information, see
[Access an environment for preparation or verification purposes](../environments/_index.md#access-an-environment-for-preparation-or-verification-purposes).

**Related topics**:

- [Environments auto-stop documentation](../environments/_index.md#stop-an-environment-after-a-certain-time-period).

---

#### `environment:kubernetes`

{{< history >}}

- `agent` keyword [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/467912) in GitLab 17.6.
- `namespace` and `flux_resource_path` keywords [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/500164) in GitLab 17.7.
- `namespace` and `flux_resource_path` keywords [deprecated](deprecated_keywords.md) in GitLab 18.4.
- `dashboard:namespace` and `dashboard:flux_resource_path` keywords [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/515854) in GitLab 18.4.

{{< /history >}}

Use the `kubernetes` keyword to configure the [dashboard for Kubernetes](../environments/kubernetes_dashboard.md)
and [GitLab-managed Kubernetes resources](../../user/clusters/agent/managed_kubernetes_resources.md) for an environment.

**Keyword type**: Job keyword. You can use it only as part of a job.

**Supported values**:

## `environment` (cont. 4)

- `agent`: A string specifying the [GitLab agent for Kubernetes](../../user/clusters/agent/_index.md). The format is `path/to/agent/project:agent-name`. If the agent is connected to the project running the pipeline, use `$CI_PROJECT_PATH:agent-name`.
- `dashboard:namespace`: A string representing the Kubernetes namespace where the environment is deployed. The namespace must be set together with the `agent` keyword. `namespace` is [deprecated](deprecated_keywords.md#environmentkubernetesnamespace-and-environmentkubernetesflux_resource_path).
- `dashboard:flux_resource_path`: A string representing the full path to the Flux resource, such as a `HelmRelease`. The Flux resource must be set together with the
  `agent` and `dashboard:namespace` keywords. `flux_resource_path` is [deprecated](deprecated_keywords.md#environmentkubernetesnamespace-and-environmentkubernetesflux_resource_path).
- `managed_resources`: A hash with the `enabled` keyword to configure the
  [GitLab-managed Kubernetes resources](../../user/clusters/agent/managed_kubernetes_resources.md) for the environment.
  - `managed_resources:enabled`: A boolean value indicating whether GitLab-managed Kubernetes resources are enabled for the environment.
- `dashboard`: A hash with the `dashboard:namespace` and `dashboard:flux_resource_path` keywords to configure the
  [dashboard for Kubernetes](../environments/kubernetes_dashboard.md) for the environment.

**Example of `environment:kubernetes`**:

```yaml
deploy:
  stage: deploy
  script: make deploy-app
  environment:
    name: production
    kubernetes:
      agent: path/to/agent/project:agent-name
      dashboard:
        namespace: my-namespace
        flux_resource_path: helm.toolkit.fluxcd.io/v2/namespaces/flux-system/helmreleases/helm-release-resource
```

**Example of `environment:kubernetes`** when disabling managed resources:
