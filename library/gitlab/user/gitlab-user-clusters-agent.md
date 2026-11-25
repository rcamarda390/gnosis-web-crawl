---
title: "Connecting a Kubernetes cluster with GitLab"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/clusters/agent
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Connecting a Kubernetes cluster with GitLab."
relates_to:
  - by-subject/gitlab/user/gitlab-user-clusters-agent-2.md
---

# Connecting a Kubernetes cluster with GitLab

> Source: https://docs.gitlab.com/user/clusters/agent · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connecting a Kubernetes cluster with GitLab.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

You can connect your Kubernetes cluster with GitLab to deploy, manage,
and monitor your cloud-native solutions.

To connect a Kubernetes cluster to GitLab, you must first [install an agent in your cluster](https://docs.gitlab.com/user/clusters/install/_index.md).

The agent runs in the cluster, and you can use it to:

- Communicate with a cluster, which is behind a firewall or NAT.
- Access API endpoints in a cluster in real time.
- Push information about events happening in the cluster.
- Enable a cache of Kubernetes objects, which are kept up-to-date with very low latency.

For more details about the agent's purpose and architecture, see the [architecture documentation](https://gitlab.com/gitlab-org/cluster-integration/gitlab-agent/-/blob/master/doc/architecture.md).

You must deploy a separate agent to every cluster you want to connect to GitLab.
The agent was designed with strong multi-tenancy support. To simplify maintenance and operations you should run only one agent per cluster.

An agent is always registered in a GitLab project.
After an agent is registered and installed, the agent connection to the cluster can be shared with other projects, groups, and users.
This approach means you can manage and configure your agent instances from GitLab itself,
and you can scale a single installation to multiple tenants.

## Supported Kubernetes versions for GitLab features

GitLab supports the following Kubernetes versions. If you want to run
GitLab in a Kubernetes cluster, you might need a different version of Kubernetes:

- For the [Helm Chart](https://docs.gitlab.com/charts/installation/cloud/).
- For [GitLab Operator](https://docs.gitlab.com/operator/installation/).

You can upgrade your
Kubernetes version to a supported version at any time:

- 1.37 (support ends when GitLab version 20.6 is released or when 1.40 becomes supported)
- 1.36 (support ends when GitLab version 20.2 is released or when 1.39 becomes supported)
- 1.35 (support ends when GitLab version 19.10 is released or when 1.38 becomes supported)

GitLab aims to support a new minor Kubernetes version three months after its initial release. GitLab supports at least three production-ready Kubernetes minor
versions at any given time.

When a new version of Kubernetes is released:

- This page updates with the results of early smoke tests within approximately
  four weeks.
- If support for a new Kubernetes version is delayed, this page updates
  with the expected GitLab support version within approximately eight weeks.

When installing the agent, use a Helm version compatible with your Kubernetes version. Other versions of Helm might not work. For a list of compatible versions, see the [Helm version support policy](https://helm.sh/docs/topics/version_skew/).

Support for deprecated APIs can be removed from the GitLab codebase when GitLab no
longer supports the Kubernetes version that only supports the deprecated API.

Some GitLab features might work on versions not listed here. [This epic](https://gitlab.com/groups/gitlab-org/-/epics/4827) tracks support for Kubernetes versions.

## Kubernetes deployment workflows

You can choose from two primary workflows. The GitOps workflow is recommended.

### GitOps workflow

GitLab recommends using [Flux for GitOps](https://docs.gitlab.com/user/clusters/gitops.md). To get started, see [Tutorial: Set up Flux for GitOps](https://docs.gitlab.com/user/clusters/getting_started.md).

### GitLab CI/CD workflow

In a [CI/CD workflow](https://docs.gitlab.com/user/clusters/ci_cd_workflow.md), you configure GitLab CI/CD to use the Kubernetes API to query and update your cluster.

This workflow is considered push-based, because GitLab pushes requests
from GitLab CI/CD to your cluster.

Use this workflow:

- When you have pipeline-driven processes.
- When you need to migrate to the agent, but the GitOps workflow doesn't support your use case.

This workflow has a weaker security model. You should not use a CI/CD workflow for production deployments.
