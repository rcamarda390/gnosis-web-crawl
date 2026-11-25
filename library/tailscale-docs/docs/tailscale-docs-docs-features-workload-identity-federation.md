---
title: "Workload identity federation"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/workload-identity-federation.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Workload identity federation."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation-2.md
---

# Workload identity federation

> Source: https://tailscale.com/docs/features/workload-identity-federation.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload identity federation.

Last validated Jan 30, 2026

Workload identity federation lets cloud-hosted infrastructure in providers like Microsoft Azure, Google Cloud Platform, Amazon Web Services, or GitHub Actions authenticate to a tailnet or the Tailscale API using provider-native identity tokens instead of Tailscale auth keys or OAuth clients. By leveraging the provider's federated OpenID Connect (OIDC) identities, tailnet administrators can streamline credential management and infrastructure automation.

## How it works

A process flow diagram for a standard workload identity federation flow, showing how a cloud workload can exchange a signed JWT from its provider with Tailscale to authenticate itself to the Tailscale API.

When a cloud workload (such as a CI job, serverless function, or virtual machine) wants to join your tailnet or call the Tailscale API, it first asks its own platform for an OIDC token.

The OIDC token is a signed JSON Web Token (JWT) that conveys three assurances from the cloud platform:

* It vouches for the workload's identity.
* It specifies exactly which workload the JWT represents.
* It declares who is permitted to consume the token.

Because the platform signs the token with its publicly advertised keys, anyone can verify the signature and trust that the claims are genuine.

Before any exchange can take place, a tailnet admin establishes trust by specifying the OIDC issuer to trust and defining claim-matching rules that map specific workloads, such as a particular GitHub repository, Google Cloud service account, or Azure workload, onto the tags and API scopes they should receive. Tokens that fail to match these rules are rejected automatically.

The workload then sends that OIDC token to Tailscale's token exchange endpoint. Behind the scenes, Tailscale fetches the issuer's public keys, validates the signature, standard claims (issuer, audience, expiry), and claim-matching rules and then returns a short-lived API token with the scopes you configured when configuring identity federation in the Tailscale admin console.

With this API token, the workload can join or manage the tailnet with the Tailscale API.

## Set up a federated identity

Before a cloud workload can use its signed OIDC token to authenticate to Tailscale, you must set up a federated identity in Tailscale and assign all necessary [scopes][docs-trust-credentials-scopes].

Federated identities can be configured using:

* The [admin console][ar-configure-admin-console]
* The [Tailscale Terraform provider][ar-configure-terraform-provider]
* [tailscale-client-go-v2][ar-configure-tailscale-client-go-v2]
* The [Tailscale API][ar-configure-api]

## Get your AWS token issuer URL

AWS workloads get OIDC tokens through [IAM outbound identity federation][xt-aws-outbound-getting-started]. Each AWS account has its own issuer URL, which in commercial AWS Regions has the form https://<unique-id>.tokens.sts.global.api.aws. AWS creates this URL when you enable outbound identity federation, a one-time setting for each AWS account.

To enable outbound identity federation, use one of the following methods:

* In the IAM console, go to Account settings (under Access management) and enable outbound identity federation. The page displays your token issuer URL.
* Use the AWS CLI. The IssuerIdentifier field in the response is your issuer URL.

```shell
aws iam enable-outbound-web-identity-federation
```

If outbound identity federation is already enabled, this command returns a FeatureEnabled error. To retrieve the issuer URL at any time, run:

```shell
aws iam get-outbound-web-identity-federation-info --query IssuerIdentifier --output text
```

> Note:
>
> Enabling outbound identity federation requires the iam:EnableOutboundWebIdentityFederation permission. Retrieving the issuer URL requires the iam:GetOutboundWebIdentityFederationInfo permission.

Use the issuer URL as the Issuer URL when you [configure a federated identity][ar-configure-admin-console], or as the issuer value in Terraform or the Tailscale API. If your workloads run in more than one AWS account, each account has a different issuer URL and needs its own federated identity.
