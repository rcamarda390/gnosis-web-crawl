---
title: "Workload identity federation: Automatic cloud token discovery and exchange"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/workload-identity-federation.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Workload identity federation: Automatic cloud token discovery and exchange."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation-6.md
---

# Workload identity federation

> Source: https://tailscale.com/docs/features/workload-identity-federation.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload identity federation: Automatic cloud token discovery and exchange.

## Automatic cloud token discovery and exchange

> Note:
>
> A device must run Tailscale v1.94.0 or later to have the --audience flag.

Tailscale can automatically detect certain cloud and CI environments and retrieve a native identity token from the platform it is running on. When enabled, the client uses this token to authenticate the node to your tailnet using workload identity federation without requiring you to manually provision or manage credentials.

This functionality is intended for non-interactive workloads, such as cloud VMs, containerized services, and CI/CD pipelines, where identity should be derived from the execution environment itself.

No long-lived credentials, access keys, or secrets are stored on disk or injected at runtime.

This behavior is enabled by passing a client ID and audience to [tailscale up][docs-tailscale-up]:

```shell
tailscale up --client-id=${CLIENT_ID} --audience=${AUDIENCE} --advertise-tags=tag:ci
```

The command expects audience to be the audience specified in the trust configuration for the federated identity referred to by client-id.

#### Supported environments

Automatic token discovery requires both a native workload identity on the platform and a matching [trust configuration][ar-set-up] in Tailscale. Once configured, the Tailscale client will obtain a provider token on your behalf on the platforms described below.

AWS

Workload environment

* The workload runs on an AWS service that supports IAM roles. For example, Elastic Cloud Compute (EC2), Elastic Container Service (ECS), or Elastic Kubernetes Service (EKS).
* An IAM role is attached to the instance, task, or pod.

IAM configuration

## Automatic cloud token discovery and exchange (cont. 1)

* Outbound identity federation is enabled for the AWS account. Refer to [Get your AWS token issuer URL][ar-aws-issuer-url].
* The IAM role's permissions policy grants permission to call sts:GetWebIdentityToken for your Tailscale audience, as in the following example.
* The role's trust policy lets the compute service (such as EC2, ECS, or EKS) assume the role. You don't need to create an IAM OIDC identity provider in AWS.

```json
{
"Version": "2012-10-17",
  "Statement": [
  {
    "Sid": "AllowGetWebIdentityTokenForTailscale",
    "Effect": "Allow",
    "Action": "sts:GetWebIdentityToken",
    "Resource": "*",
    "Condition": {
      "ForAnyValue:StringEquals": {
        "sts:IdentityTokenAudience": "{YOUR_TAILSCALE_AUDIENCE}"
      },
      "NumericLessThanEquals": {
        "sts:DurationSeconds": "300"
      }
    }
  }
  ]
}
```

Tailscale configuration

* A workload identity federation configuration exists in Tailscale that:
  * Trusts the AWS token issuer.
  * Expects the correct audience (aud).
  * Matches any required role or environment-specific claims.

Google Cloud

Workload environment

* The workload runs on a Google Cloud Platform (GCP) service that exposes the metadata server. For example, Google Compute Engine (GCE) or Google Kubernetes Engine (GKE).
* A service account is attached to the VM or workload.

IAM configuration

* The service account must be allowed to mint identity tokens.
* The workload must be permitted to request identity tokens for the configured audience.

Tailscale configuration

* A workload identity federation configuration exists in Tailscale that:
  * Trusts the GCP token issuer.
  * Expects the configured audience.
  * Optionally matches service account–specific claims.

GitHub Actions

Workflow configuration

* The workflow runs on a GitHub-hosted or self-hosted runner that supports OIDC.
* The workflow explicitly enables OIDC token issuance:

```yaml
permissions:
  id-token: write
```
