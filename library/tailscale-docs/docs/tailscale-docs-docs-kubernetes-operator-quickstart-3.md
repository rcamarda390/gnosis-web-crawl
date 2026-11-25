---
title: "Quickstart tutorial for the Tailscale Kubernetes Operator: Access the API server securely"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/quickstart.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Quickstart tutorial for the Tailscale Kubernetes Operator: Access the API server securely."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart-4.md
---

# Quickstart tutorial for the Tailscale Kubernetes Operator

> Source: https://tailscale.com/docs/kubernetes-operator/quickstart.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quickstart tutorial for the Tailscale Kubernetes Operator: Access the API server securely.

## Access the API server securely

Use the Tailscale Kubernetes Operator to securely access your cluster's [API server][xt-k8s-api-server] over your tailnet.

When the Operator was installed by the 00-setup.sh script, it was configured with the --set-string apiServerProxyConfig.mode="true" flag. This enables the [API server proxy][docs-api-server-proxy] feature, which runs a proxy in the Operator's pod that lets you securely access the Kubernetes API server over the tailnet.

To access the API server over Tailscale, update your [kubeconfig][xt-k8s-kubeconfig] to point at the proxy. Use the [tailscale configure kubeconfig][docs-api-server-proxy] command, which adds a new context to your kubeconfig that routes through the Tailscale proxy:

```shell
tailscale configure kubeconfig <operator-hostname>
```

To make things faster, the 01-api-access.sh script does this for you. It waits for the API server proxy to be ready, then runs tailscale configure kubeconfig for both clusters.

1. Run the script:

   ```shell
   ./01-api-access.sh
   ```

2. After the script completes, you can access your clusters using the new kubeconfig entries. Try running a kubectl command against one of the clusters:

   ```shell
   kubectl get nodes
   ```

You are now accessing your cluster's API server securely over Tailscale, without exposing it to the public internet.

What about RBAC?

You might be wondering how [Role-Based Access Control (RBAC)][xt-k8s-rbac] works with the API server proxy. The 00-setup.sh script creates a ClusterRoleBinding to grant your Tailscale user cluster-admin privileges:

```shell
kubectl --context ${CLUSTER_1} create clusterrolebinding ts-cluster-admin --clusterrole=cluster-admin --user=${ts_user}
```

The Tailscale API Server Proxy embeds the user's identity into the request headers. This means you can use standard Kubernetes RBAC to control access based on Tailscale identities.

You can inspect the ClusterRoleBinding by running:

```shell
kubectl describe clusterrolebinding ts-cluster-admin
```

## Access the API server securely (cont. 1)

The output displays your Tailscale user identity (typically your email address) in the Subjects field.

```
Name:         ts-cluster-admin
Labels:       <none>
Annotations:  <none>
Role:
 Kind:  ClusterRole
 Name:  cluster-admin
Subjects:
 Kind  Name                  Namespace
  ----  ----                  ---------
  User  alice@example.com
```

For more information, refer to [Access the Kubernetes API server over Tailscale][docs-api-server-proxy].

## Expose a service with a Tailscale Ingress

Next, expose a workload running in your cluster to your tailnet by using a [Tailscale Ingress][docs-ingress]. This section uses a Tailscale-themed demo web app.

1. Deploy the "Tailnet Connect" game to cluster-1:

   ```shell
   ./02-tailnet-connect-game.sh
   ```

   This script applies the ingress/deploy.yaml manifest, which creates a standard Kubernetes [Deployment][xt-k8s-deployment] and [Service][xt-k8s-service] for the application.

2. Expose the game to your tailnet using a Tailscale Ingress:

   ```shell
   ./03-tailnet-connect-game-ingress.sh
   ```

   This script applies the ingress/ingress.yaml manifest. The key parts of this file are:

   ```yaml
   # ingress/ingress.yaml
   apiVersion: networking.k8s.io/v1
   kind: Ingress
   metadata:
     name: tailnet-connect-game
   spec:
     defaultBackend:
       service:
         name: tailnet-connect-game
         port:
           number: 80
     ingressClassName: tailscale
     tls:
       - hosts:
           - tailnet-connect-game
   ```

   By setting spec.ingressClassName to tailscale, you are asking the Tailscale Kubernetes Operator to handle this Ingress. The Operator provisions a new Tailscale node in your tailnet and proxies traffic to the backend service.

3. It may take a minute or two for the Ingress to be fully configured and for the TLS certificates to be issued and configured. You can check its status by running:

   ```shell
   kubectl get ingress tailnet-connect-game
   ```

   After the ADDRESS field is populated with a [MagicDNS][docs-magicdns] name, copy it and open it in your web browser to play the game.
