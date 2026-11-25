---
title: "Install the Tailscale Kubernetes Operator: Install using static manifests with kubectl"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/kubernetes-operator/install-operator.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Install the Tailscale Kubernetes Operator: Install using static manifests with kubectl."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-kubernetes-operator-install-operator.md
---

# Install the Tailscale Kubernetes Operator

> Source: https://tailscale.com/docs/kubernetes-operator/install-operator.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Install the Tailscale Kubernetes Operator: Install using static manifests with kubectl.

## Install using static manifests with kubectl

1. Download the Tailscale Kubernetes Operator [manifest file][xt-gh-tailscale-k8s-operator] from the [tailscale/tailscale][xt-gh-tailscale-repo] repository.

2. Edit your version of the manifest file:

   * Find # SET CLIENT ID HERE and replace it with your OAuth client ID.
   * Find # SET CLIENT SECRET HERE and replace it with your OAuth client secret. The OAuth client secret is case-sensitive.

   For both the client ID and secret, quote the value to avoid any potential YAML misinterpretation of unquoted strings. For example, use:

   ```yaml
   client_id: "k123456CNTRL"
   client_secret: "tskey-client-k123456CNTRL-abcdef"
   ```

3. Apply the edited file to your Kubernetes cluster:

   ```shell
   kubectl apply -f operator.yaml
   ```

4. [Validate][ar-validation] that the operator has successfully joined your tailnet.

## Validation

To verify that the Tailscale operator has joined your tailnet, open the [Machines](https://console.tailscale.com/admin/machines) page of the admin console and look for a node named tailscale-operator (or your customized hostname) tagged with the tag:k8s-operator tag.

It may take some time for the operator to join your tailnet as the container image downloads and the Pod starts.

## Further exploration

* Follow a step-by-step introduction to the operator in the [hands-on walk through][docs-k8s-walkthrough].
* [Access][docs-k8s-api-access] the Kubernetes API over Tailscale.
* [Expose][docs-k8s-ingress] a cluster workload to your tailnet.
* [Access][docs-k8s-egress] a tailnet node or service from Kubernetes.
* Configure [multi-cluster ingress][docs-k8s-multi-cluster-ingress].
* Enable [kubectl session recording][docs-k8s-session-recording].
* [Host][docs-k8s-host-resources] Tailscale resources in Kubernetes.
* [Configure][docs-operator-customization] advanced operator settings.
* [Troubleshoot][docs-operator-troubleshooting] deployment and connectivity issues.

[ar-helm]: #install-using-helm

[ar-static-manifests]: #install-using-static-manifests-with-kubectl

[ar-validation]: #validation

[docs-api]: /docs/reference/tailscale-api

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-k8s-api-access]: /docs/kubernetes-operator/api-server-access/setup-api-over-tailscale

[docs-k8s-compatibility]: /docs/kubernetes-operator/reference/compatibility

[docs-k8s-egress]: /docs/kubernetes-operator/egress

[docs-k8s-host-resources]: /docs/kubernetes-operator/connector/deploy-subnet-router

[docs-k8s-ingress]: /docs/kubernetes-operator/ingress

[docs-k8s-multi-cluster-ingress]: /docs/kubernetes-operator/ingress/multi-cluster

[docs-k8s-session-recording]: /docs/kubernetes-operator/recorder

[docs-k8s-workload-identity]: /docs/kubernetes-operator/manage-and-configure/workload-identity-federation

[docs-k8s-walkthrough]: /docs/kubernetes-operator/quickstart

[docs-oauth-clients]: /docs/features/oauth-clients

[docs-oauth-clients-setup]: /docs/features/oauth-clients#setting-up-an-oauth-client

[docs-operator-customization]: /docs/kubernetes-operator/concepts/proxyclass

[docs-operator-troubleshooting]: /docs/kubernetes-operator/reference/troubleshooting

[docs-tags]: /docs/features/tags

[docs-versions]: /docs/reference/tailscale-client-versions

## Further exploration (cont. 1)

[xt-gh-tailscale-k8s-operator]: https://github.com/tailscale/tailscale/blob/main/cmd/k8s-operator/deploy/manifests/operator.yaml

[xt-gh-tailscale-repo]: https://github.com/tailscale/tailscale
