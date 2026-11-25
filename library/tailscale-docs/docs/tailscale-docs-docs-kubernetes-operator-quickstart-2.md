---
title: "Quickstart tutorial for the Tailscale Kubernetes Operator: Create OAuth credentials and configure secrets"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/quickstart.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Quickstart tutorial for the Tailscale Kubernetes Operator: Create OAuth credentials and configure secrets."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-quickstart-3.md
---

# Quickstart tutorial for the Tailscale Kubernetes Operator

> Source: https://tailscale.com/docs/kubernetes-operator/quickstart.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quickstart tutorial for the Tailscale Kubernetes Operator: Create OAuth credentials and configure secrets.

## Create OAuth credentials and configure secrets

The Tailscale Kubernetes Operator needs [OAuth credentials][docs-oauth-clients] to interact with the Tailscale API on your behalf. For this topic, you need to create two separate OAuth clients and configure the corresponding Kubernetes secrets.

Cluster 1:

1. Go to the [Trust credentials](https://console.tailscale.com/admin/settings/trust-credentials) page of the admin console.
2. Select + Credential.
3. Give the client a description, for example, cluster-1-operator.
4. Add the following scopes:
   * General > Services: Read and Write
   * Devices > Core: Read and Write
   * Keys > Auth Keys: Read and Write
5. In the Tags box, select Add tags and select tag:k8s-operator. If you cannot find this tag in the list, refer to the [previous section][ar-configure-acls].
6. Select Generate credential.
7. Copy the Client ID and Client secret.
8. Open cluster-1-oauth.yaml and enter the Client ID and Client secret in the corresponding fields. The credentials should be in plaintext.

   ```yaml
   apiVersion: v1
   kind: Secret
   metadata:
     name: operator-oauth
     namespace: tailscale
   stringData:
     client_id: "your-client-id-for-cluster-1"
     client_secret: "your-client-secret-for-cluster-1"
   ```

Cluster 2:

Repeat the process above to generate and populate the credentials in the cluster-2-oauth.yaml secret. Be sure to give the OAuth client a unique description, for example cluster-2-operator.

## Run the setup script

Now you are ready to set up the Kubernetes clusters and install the Tailscale operator on them. The 00-setup.sh script handles this for you. You have two options for which clusters to use:

Option 1: Use kind to create local clusters

If you have kind installed, you can have the script create two local clusters for you.

Run the script from the root of the repository:

```shell
./00-setup.sh
```

The script:

* Creates two kind clusters named cluster-1 and cluster-2.
* Installs the Tailscale Kubernetes Operator in each cluster using [Helm][xt-helm].
* Applies the OAuth secrets you created.
* Configures the Operator for each cluster.

Option 2: Bring your own clusters

If you want to use your own existing Kubernetes clusters, specify their kubectl contexts as environment variables.

If you choose this option, Tailscale recommends consulting the Operator documentation to check [Kubernetes version][docs-k8s-compatibility] and [CNI][docs-cni-compatibility] compatibility.

> Warning:
>
> To enable the first section (Secure API Server Access), the setup script creates a [ClusterRoleBinding][xt-k8s-clusterrolebinding] that grants your tailnet user cluster-admin on the cluster. Do not run this against production clusters.

When you're ready, run the script with the CLUSTER_1 and CLUSTER_2 environment variables set to your cluster contexts:

```shell
CLUSTER_1=<your-cluster-1-context> CLUSTER_2=<your-cluster-2-context> ./00-setup.sh
```

The script then performs the same operator installation and configuration steps on your specified clusters.

After the script finishes, you have two Kubernetes clusters ready to go.

## Use cases

Now that the setup is complete, try out some use cases for the Tailscale Kubernetes Operator.
