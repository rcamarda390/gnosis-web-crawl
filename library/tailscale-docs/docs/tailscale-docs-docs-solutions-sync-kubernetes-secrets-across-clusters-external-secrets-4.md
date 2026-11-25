---
title: "Sync Kubernetes secrets across clusters with External Secrets Operator: Configure a ClusterSecretStore"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/sync-kubernetes-secrets-across-clusters-external-secrets.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Sync Kubernetes secrets across clusters with External Secrets Operator: Configure a ClusterSecretStore."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-sync-kubernetes-secrets-across-clusters-external-secrets.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-sync-kubernetes-secrets-across-clusters-external-secrets-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-sync-kubernetes-secrets-across-clusters-external-secrets-5.md
---

# Sync Kubernetes secrets across clusters with External Secrets Operator

> Source: https://tailscale.com/docs/solutions/sync-kubernetes-secrets-across-clusters-external-secrets.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sync Kubernetes secrets across clusters with External Secrets Operator: Configure a ClusterSecretStore.

## Configure a ClusterSecretStore

Create a ClusterSecretStore in each workload cluster that points to the source cluster through the Tailscale egress service. This tells ESO how to connect to the remote cluster and authenticate.

First, create a placeholder token secret. The Tailscale API server proxy handles authentication through impersonation (configured in the access control policies above), so the bearer token is not used directly. However, ESO's Kubernetes provider requires a token reference in the ClusterSecretStore spec:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: tailscale-api-token
  namespace: external-secrets
type: Opaque
stringData:
  token: "unused"
```

> Note:
>
> The bearer token value is "unused" because authentication is handled entirely by Tailscale impersonation.

Then create the ClusterSecretStore:

```yaml
apiVersion: external-secrets.io/v1
kind: ClusterSecretStore
metadata:
  name: kubernetes-source
spec:
  provider:
    kubernetes:
      remoteNamespace: default
      server:
        url: https://source-k8s-operator.<YOUR_TAILNET_NAME>.ts.net
      auth:
        token:
          bearerToken:
            name: tailscale-api-token
            namespace: external-secrets
            key: token
```

The server.url uses the MagicDNS hostname, which resolves to the egress service's ClusterIP inside the workload cluster. The TLS certificate served by the Tailscale API server proxy is valid for this hostname, so no caBundle is needed. ESO falls back to system certificate authority (CA) roots when no CA is explicitly configured, and Let's Encrypt certificates (used by Tailscale) are included in the system trust store.

When a request arrives at the API server proxy, Tailscale identifies the source device, maps it to the impersonation groups defined in your access control policy, and forwards the request with those credentials. The ESO Kubernetes provider requires a bearerToken field, so a placeholder secret satisfies the schema.

Apply the ClusterSecretStore:

## Configure a ClusterSecretStore (cont. 1)

```shell
kubectl apply -f cluster-secret-store.yaml
```

Verify the store is healthy:

```shell
kubectl get clustersecretstore kubernetes-source
```

The STATUS column should show Valid, meaning ESO can successfully connect to the source cluster.

## Create an ExternalSecret

With the ClusterSecretStore configured, you can now create ExternalSecret resources that pull specific secrets from the source cluster into the workload cluster. For example, to sync a TLS certificate:

```yaml
apiVersion: external-secrets.io/v1
kind: ExternalSecret
metadata:
  name: <YOUR_SECRET_NAME>
  namespace: <YOUR_NAMESPACE>
spec:
  refreshInterval: 1h
  secretStoreRef:
    kind: ClusterSecretStore
    name: kubernetes-source
  target:
    name: <YOUR_SECRET_NAME>
    creationPolicy: Owner
  data:
    - secretKey: ca.crt
      remoteRef:
        key: <YOUR_SOURCE_SECRET>
        property: ca.crt
    - secretKey: tls.crt
      remoteRef:
        key: <YOUR_SOURCE_SECRET>
        property: tls.crt
    - secretKey: tls.key
      remoteRef:
        key: <YOUR_SOURCE_SECRET>
        property: tls.key
```

Apply the ExternalSecret:

```shell
kubectl apply -f external-secret.yaml
```

Verify the secret was synced:

```shell
kubectl get externalsecret <YOUR_SECRET_NAME> -n <YOUR_NAMESPACE>
```

The STATUS column should show SecretSynced. ESO will re-fetch the secret from the source cluster at the refreshInterval you specified, keeping the workload cluster's copy up to date automatically.
