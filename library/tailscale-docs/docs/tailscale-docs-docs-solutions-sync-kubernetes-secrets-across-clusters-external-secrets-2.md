---
title: "Sync Kubernetes secrets across clusters with External Secrets Operator: Configure access control policies"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/sync-kubernetes-secrets-across-clusters-external-secrets.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Sync Kubernetes secrets across clusters with External Secrets Operator: Configure access control policies."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-sync-kubernetes-secrets-across-clusters-external-secrets.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-sync-kubernetes-secrets-across-clusters-external-secrets-3.md
---

# Sync Kubernetes secrets across clusters with External Secrets Operator

> Source: https://tailscale.com/docs/solutions/sync-kubernetes-secrets-across-clusters-external-secrets.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sync Kubernetes secrets across clusters with External Secrets Operator: Configure access control policies.

## Configure access control policies

External Secrets Operator authenticates to the source cluster's API server through Tailscale [Kubernetes impersonation][docs-app-capabilities]. You need to configure [access control policies][docs-access-control] that grant the workload clusters permission to read secrets from the source cluster.

Add the following [grants][docs-grants] to your tailnet policy file. You can update the tailnet policy file from the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console:

> Note:
>
> This grants policy uses [application capabilities][docs-app-capabilities] to provide fine-grained access to the source cluster's Kubernetes API. The impersonate field controls which Kubernetes groups the workload cluster's operator can act as.

```json
{
  "grants": [
    {
      "src": ["tag:k8s-operator"],
      "dst": ["tag:k8s-operator"],
      "app": {
        "tailscale.com/cap/kubernetes": [
          {
            "impersonate": {
              "groups": ["tailscale:external-secrets"]
            }
          }
        ]
      }
    }
  ]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

This policy lets any device tagged k8s-operator to impersonate the tailscale:external-secrets group when accessing another k8s-operator device's Kubernetes API.

The impersonate.groups field is the key connection between Tailscale access control and Kubernetes RBAC. When ESO's request reaches the source cluster's API server proxy, Tailscale identifies the calling device, checks that it has a matching grant, and forwards the request with the [Kubernetes impersonation header][xt-k8s-impersonation] Impersonate-Group: tailscale:external-secrets. The Kubernetes API server then evaluates the request as if it came from a member of that group. This means you control what ESO can do by creating a Kubernetes ClusterRoleBinding that binds the impersonated group to a ClusterRole.

## Configure access control policies (cont. 1)

> Note:
>
> Use a dedicated impersonation group like tailscale:external-secrets rather than system:masters. This follows the principle of least privilege, granting only the permissions ESO needs rather than full cluster admin access.

## Create RBAC for the impersonated group on the source cluster

The grant above causes requests from workload clusters to arrive at the source cluster's API server as the tailscale:external-secrets group. You now need to bind that group to a Kubernetes ClusterRole that grants the permissions ESO requires.

Create a ClusterRole and ClusterRoleBinding on the source cluster:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: external-secrets-reader
rules:
  - apiGroups: [""]
    resources: ["secrets"]
    verbs: ["get", "list", "watch"]
  - apiGroups: ["authorization.k8s.io"]
    resources: ["selfsubjectrulesreviews"]
    verbs: ["create"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: external-secrets-reader
subjects:
  - kind: Group
    name: tailscale:external-secrets
    apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: external-secrets-reader
  apiGroup: rbac.authorization.k8s.io
```

The ClusterRoleBinding subject group (tailscale:external-secrets) must match the impersonate.groups value in the grant exactly. The selfsubjectrulesreviews permission is required because ESO performs a self-check to verify it has the necessary permissions before attempting to read secrets.

Apply this to the source cluster:

```shell
kubectl apply -f rbac.yaml --context source-k8s-operator.<YOUR_TAILNET_NAME>.ts.net
```
