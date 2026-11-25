---
title: "Sync Kubernetes secrets across clusters with External Secrets Operator: Conclusion"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/sync-kubernetes-secrets-across-clusters-external-secrets.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Sync Kubernetes secrets across clusters with External Secrets Operator: Conclusion."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-sync-kubernetes-secrets-across-clusters-external-secrets.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-sync-kubernetes-secrets-across-clusters-external-secrets-4.md
---

# Sync Kubernetes secrets across clusters with External Secrets Operator

> Source: https://tailscale.com/docs/solutions/sync-kubernetes-secrets-across-clusters-external-secrets.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sync Kubernetes secrets across clusters with External Secrets Operator: Conclusion.

## Conclusion

You've configured External Secrets Operator to sync secrets between Kubernetes clusters over Tailscale's private network. Secrets are fetched directly from the source cluster's API server through an encrypted mesh connection, with no intermediate storage or internet exposure.

This configuration provides several key benefits:

* No secrets in Git: Credentials are synced at runtime from the source of truth, not committed to repositories.
* Automatic rotation: ESO re-fetches secrets on a configurable interval, picking up rotations without manual intervention.
* Private connectivity: The source cluster's API server is never exposed to the internet. All traffic flows through Tailscale's encrypted network.
* Fine-grained access: Tailscale impersonation and Kubernetes RBAC work together to grant ESO exactly the permissions it needs and nothing more.
* Scalable: Adding a new workload cluster requires only a new egress service and ClusterSecretStore. No changes are needed on the source cluster.

For advanced configurations, explore [customizing the Tailscale Kubernetes Operator][docs-operator-customization] or refer to the [External Secrets Operator documentation][xt-external-secrets] for additional providers and secret store types.

[docs-access-control]: /docs/features/access-control/acls

[docs-app-capabilities]: /docs/features/access-control/grants/grants-app-capabilities#tailscale-kubernetes-operator

[docs-dns-nameserver]: /docs/reference/dns-in-tailscale#tailscale-dns-settings

[docs-grants]: /docs/features/access-control/grants

[docs-magicdns]: /docs/features/magicdns

[docs-operator-customization]: /docs/kubernetes-operator/reference/tags

[docs-operator-install]: /docs/kubernetes

[docs-operator-oauth]: /docs/kubernetes-operator/install-operator#configure-tags-and-oauth-credentials

[docs-proxy-group]: /docs/kubernetes-operator/concepts/proxygroup

[xt-eso-kubernetes-provider]: https://external-secrets.io/latest/provider/kubernetes/

## Conclusion (cont. 1)

[xt-external-secrets]: https://external-secrets.io/

[xt-k8s-impersonation]: https://kubernetes.io/docs/reference/access-authn-authz/authentication/#user-impersonation
