---
title: "Connect Kubernetes pods to your tailnet using a sidecar: (Optional) Persistent volume"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect Kubernetes pods to your tailnet using a sidecar: (Optional) Persistent volume."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-kubernetes-pods-to-tailnet-using-sidecar-3.md
---

# Connect Kubernetes pods to your tailnet using a sidecar

> Source: https://tailscale.com/docs/solutions/connect-kubernetes-pods-to-tailnet-using-sidecar.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect Kubernetes pods to your tailnet using a sidecar: (Optional) Persistent volume.

## (Optional) Persistent volume

If your cluster restricts Secret write access, mount a PersistentVolumeClaim and use TS_STATE_DIR:

```yaml
env:
  - name: TS_STATE_DIR
    value: /var/lib/tailscale
  - name: TS_KUBE_SECRET
    value: ""
volumes:
  - name: tailscale-state
    persistentVolumeClaim:
      claimName: tailscale-state
```

## (Optional) Preserve container states

An emptyDir volume with TS_STATE_DIR preserves state across container crashes within the same pod, but state is lost on pod restarts. This is better than mem: but not suitable for workloads with frequent pod churn.

```yaml
env:
  - name: TS_STATE_DIR
    value: /var/lib/tailscale
  - name: TS_KUBE_SECRET
    value: ""
volumes:
  - name: tailscale-state
    emptyDir: {}
```

## Step 2: Configure RBAC for Secret state storage

The Tailscale container needs permissions to manage its own state Secret. The Role definition in the [complete manifest][ar-manifest] grants the minimum required permissions:

```yaml
rules:
  - apiGroups: [""]
    resources: ["secrets"]
    verbs: ["get", "create", "update", "patch"]
```

For tighter security, pre-create the state Secrets and scope the Role to specific Secret names using resourceNames. With a StatefulSet named my-app and 2 replicas:

```yaml
rules:
  - apiGroups: [""]
    resources: ["secrets"]
    verbs: ["get", "update", "patch"]
    resourceNames: ["my-app-0", "my-app-1"]
```

> Note:
>
> Kubernetes RBAC cannot restrict create requests by resourceNames. If you need the sidecar to create state Secrets automatically, do not use resourceNames. To restrict Secret creation, use a ValidatingAdmissionPolicy or webhook.

## Step 3: Authenticate the sidecar

The deployment manifest uses an [OAuth client][docs-oauth-clients], which is the recommended authentication method for Kubernetes workloads.

OAuth client secrets register devices as [ephemeral nodes][docs-ephemeral-nodes] by default, which conflicts with the goal of stable per-pod identity across restarts. Because this guide uses persistent state (TS_KUBE_SECRET), append ?ephemeral=false&preauthorized=true to the client secret so that devices are non-ephemeral and skip device approval on first registration:

```shell
kubectl create secret generic tailscale-oauth \
  --from-literal=TS_CLIENT_ID=<YOUR_CLIENT_ID> \
  --from-literal=TS_CLIENT_SECRET='tskey-client-<YOUR_SECRET>?ephemeral=false&preauthorized=true'
```

If you are not persisting state and want devices cleaned up automatically when pods are deleted, omit the ephemeral query parameter to keep the default ephemeral behavior.

### (Alternative) Use a static auth key

If you prefer a static [auth key][docs-auth-keys], replace the OAuth environment variables in the manifest with:

```yaml
- name: TS_AUTHKEY
  valueFrom:
    secretKeyRef:
      name: tailscale-auth
      key: TS_AUTHKEY
```

### (Alternative) Use workload identity federation

For environments with a supported identity provider, such as GitHub Actions, Amazon Web Services (AWS), Google Cloud Platform (GCP), or Azure, you can use [workload identity federation][docs-wif] to authenticate without storing long-lived secrets:

```yaml
- name: TS_CLIENT_ID
  value: <YOUR_CLIENT_ID>
- name: TS_AUDIENCE
  value: <YOUR_AUDIENCE>
```

Set TS_AUDIENCE to the audience value configured in your federated identity's trust configuration in the admin console. Containerboot automatically obtains an ID token from the environment and exchanges it for a Tailscale auth credential. Refer to the [workload identity federation documentation][docs-wif] for provider-specific setup.
