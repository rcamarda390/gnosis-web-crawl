---
title: "CI/CD YAML syntax reference: environment (cont. 4)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: environment (cont. 4)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-28.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-30.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: environment (cont. 4).

## environment (cont. 4)

- agent: A string specifying the [GitLab agent for Kubernetes](by-subject/gitlab/user/gitlab-user-clusters-agent.md). The format is path/to/agent/project:agent-name. If the agent is connected to the project running the pipeline, use $CI_PROJECT_PATH:agent-name.
- dashboard:namespace: A string representing the Kubernetes namespace where the environment is deployed. The namespace must be set together with the agent keyword. namespace is [deprecated](https://docs.gitlab.com/ci/deprecated_keywords.md#environmentkubernetesnamespace-and-environmentkubernetesflux_resource_path).
- dashboard:flux_resource_path: A string representing the full path to the Flux resource, such as a HelmRelease. The Flux resource must be set together with the
  agent and dashboard:namespace keywords. flux_resource_path is [deprecated](https://docs.gitlab.com/ci/deprecated_keywords.md#environmentkubernetesnamespace-and-environmentkubernetesflux_resource_path).
- managed_resources: A hash with the enabled keyword to configure the
  [GitLab-managed Kubernetes resources](https://docs.gitlab.com/user/clusters/agent/managed_kubernetes_resources.md) for the environment.
  - managed_resources:enabled: A boolean value indicating whether GitLab-managed Kubernetes resources are enabled for the environment.
- dashboard: A hash with the dashboard:namespace and dashboard:flux_resource_path keywords to configure the
  [dashboard for Kubernetes](https://docs.gitlab.com/environments/kubernetes_dashboard.md) for the environment.

Example of environment:kubernetes:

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

Example of environment:kubernetes when disabling managed resources:

## environment (cont. 5)

```yaml
deploy:
  stage: deploy
  script: make deploy-app
  environment:
    name: production
    kubernetes:
      agent: path/to/agent/project:agent-name
      managed_resources:
        enabled: false
      dashboard:
        namespace: my-namespace
        flux_resource_path: helm.toolkit.fluxcd.io/v2/namespaces/flux-system/helmreleases/helm-release-resource
```

This configuration:

- Sets up the deploy job to deploy to the production environment.
- Associates the [agent](by-subject/gitlab/user/gitlab-user-clusters-agent.md) named agent-name with the environment.
- Configures the [dashboard for Kubernetes](https://docs.gitlab.com/environments/kubernetes_dashboard.md) for an environment with
  the namespace my-namespace and the flux_resource_path set to
  helm.toolkit.fluxcd.io/v2/namespaces/flux-system/helmreleases/helm-release-resource.

Additional details:

- To use the dashboard, you must
  [install the GitLab agent for Kubernetes](https://docs.gitlab.com/user/clusters/agent/install/_index.md) and
  [configure user_access](https://docs.gitlab.com/user/clusters/agent/user_access.md)
  for the environment's project or its parent group.
- The user running the job must be authorized to access the cluster agent.
  Otherwise, the dashboard ignores the agent, namespace, and flux_resource_path attributes.
- If you only want to set the agent, you do not have to set the namespace, and cannot set flux_resource_path. However, this configuration lists all namespaces in a cluster in the dashboard for Kubernetes.

#### environment:deployment_tier

- Support for CI/CD variables [added](https://gitlab.com/gitlab-org/gitlab/-/issues/365402) in GitLab 18.5.

Use the deployment_tier keyword to specify the tier of the deployment environment.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: One of the following:
