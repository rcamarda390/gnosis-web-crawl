---
title: "Connecting a Kubernetes cluster with GitLab: Agent connection technical details"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/clusters/agent
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Connecting a Kubernetes cluster with GitLab: Agent connection technical details."
relates_to:
  - by-subject/gitlab/user/gitlab-user-clusters-agent.md
---

# Connecting a Kubernetes cluster with GitLab

> Source: https://docs.gitlab.com/user/clusters/agent · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connecting a Kubernetes cluster with GitLab: Agent connection technical details.

## Agent connection technical details

The agent opens a bidirectional channel to KAS for communication.
This channel is used for all communication between the agent and KAS:

- Each agent can maintain up to 500 logical gRPC streams, including active and idle streams.
- The number of TCP connections used by the gRPC streams is determined by gRPC itself.
- Each connection has a maximum lifetime of two hours, with a one-hour grace period.
  - A proxy in front of KAS might influence the maximum lifetime of connections. On GitLab.com, this is [two hours](https://gitlab.com/gitlab-cookbooks/gitlab-haproxy/-/blob/68df3484087f0af368d074215e17056d8ab69f1c/attributes/default.rb#L217). The grace period is 50% of the maximum lifetime.

For detailed information about channel routing, see [Routing KAS requests in the agent](https://gitlab.com/gitlab-org/cluster-integration/gitlab-agent/-/blob/master/doc/kas_request_routing.md).

## Receptive agents

- Tier: Ultimate
- Offering: GitLab Self-Managed

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/12180) in GitLab 17.4.

Receptive agents allow GitLab to integrate with Kubernetes clusters that cannot establish a network connection
to the GitLab instance, but can be connected to by GitLab. For example, this can occur when:

1. GitLab runs in a private network or behind a firewall, and is only accessible through VPN.
1. The Kubernetes cluster is hosted by a cloud provider, but is exposed to the internet or is reachable from the private network.

When this feature is enabled, GitLab connects to the agent with the provided URL.
You can use agents and receptive agents simultaneously.

## Kubernetes integration glossary

This glossary provides definitions for terms related to the GitLab Kubernetes integration.

| Term | Definition | Scope |
| --- | --- | --- |
| GitLab agent for Kubernetes | The overall offering, including related features and the underlying components agentk and kas. | GitLab, Kubernetes, Flux |
| agentk | The cluster-side component that maintains a secure connection to GitLab for Kubernetes management and deployment automation. | GitLab |
| GitLab agent server for Kubernetes (kas) | The GitLab-side component of GitLab that handles operations and logic for the Kubernetes agent integration. Manages the connection and communication between GitLab and Kubernetes clusters. | GitLab |
| Pull-based deployment | A deployment method where Flux checks for changes in a Git repository and automatically applies these changes to the cluster. | GitLab, Kubernetes |
| Push-based deployment | A deployment method where updates are sent from GitLab CI/CD pipelines to the Kubernetes cluster. | GitLab |
| Flux | An open-source GitOps tool that integrates with the agent for pull-based deployments. | GitOps, Kubernetes |
| GitOps | A set of practices that involve using Git for version control and collaboration in the management and automation of cloud and Kubernetes resources. | DevOps, Kubernetes |
| Kubernetes namespace | A logical partition in a Kubernetes cluster that divides cluster resources between multiple users or environments. | Kubernetes |

## Related topics

- [GitOps workflow](https://docs.gitlab.com/user/clusters/gitops.md)
- [GitOps examples and learning materials](https://docs.gitlab.com/user/clusters/gitops.md#related-topics)
- [GitLab CI/CD workflow](https://docs.gitlab.com/user/clusters/ci_cd_workflow.md)
- [Install the agent](https://docs.gitlab.com/user/clusters/install/_index.md)
- [Work with the agent](https://docs.gitlab.com/user/clusters/work_with_agent.md)
- [Migrate to the agent for Kubernetes from the legacy certificate-based integration](https://docs.gitlab.com/infrastructure/clusters/migrate_to_gitlab_agent.md)
- [Troubleshooting](https://docs.gitlab.com/user/clusters/troubleshooting.md)
- [Guided explorations for a production ready GitOps setup](https://gitlab.com/groups/guided-explorations/gl-k8s-agent/gitops/-/wikis/home#gitlab-agent-for-kubernetes-gitops-working-examples)
- [CI/CD for Kubernetes examples and learning materials](https://docs.gitlab.com/user/clusters/ci_cd_workflow.md#related-topics)
- [Contribute to the agent's development](https://gitlab.com/gitlab-org/cluster-integration/gitlab-agent/-/tree/master/doc)
