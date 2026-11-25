---
title: "AWS ALB (Application Load Balancer): Step 1: Configure ALB OIDC authentication"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/aws-alb.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use AWS ALB (Application Load Balancer): Step 1: Configure ALB OIDC authentication."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-auth-proxy-aws-alb.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-auth-proxy-aws-alb-3.md
---

# AWS ALB (Application Load Balancer)

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/aws-alb.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS ALB (Application Load Balancer): Step 1: Configure ALB OIDC authentication.

## Step 1: Configure ALB OIDC authentication

1. Add an authenticate-oidc action to your listener rule

In the EC2 console, open your Application Load Balancer's HTTPS listener and edit the rule that routes to Bifrost. Add an Authenticate action of type OIDC ahead of the Forward action, and enter your identity provider's issuer, authorization, token, and user-info endpoints plus the client ID and secret.

Follow the AWS guide for the full setup: [Authenticate users using an Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/listener-authenticate-users.html). Only users who complete authentication will ever reach Bifrost.

2. Copy the load balancer ARN and region

You need two values from AWS:

| Value | Where to find it |
| - | - |
| Load balancer ARN | On the load balancer's Description tab, copy the ARN (e.g. arn:aws:elasticloadbalancing:us-east-1:123456789012:loadbalancer/app/my-alb/50dc6c495c0c9188). Bifrost pins the token's signer to this ARN. |
| Region | The AWS region of the load balancer (e.g. us-east-1). Bifrost derives it from the ARN automatically, so this is only needed as an override. |

## Step 2: Pass through IdP claims (full mode only)

Skip this step if you're using login-only mode.

For full mode, the IdP attributes you map on (groups, roles, department, etc.) must be present in the x-amzn-oidc-data token. The ALB populates that token from the claims your IdP returns, so enable the relevant OIDC scopes/claims on the ALB's OIDC provider and confirm the group or role claim is included.

> [!NOTE]
>
> Any claim the ALB includes in the x-amzn-oidc-data token becomes available for attribute mapping in Bifrost.

## Step 3: Enable the Identity-Aware Proxy in Bifrost

1. Open your provider's configuration

In the Bifrost dashboard, go to Governance → User Provisioning and open the identity provider you want to front with the ALB. Continue to the Provider Configuration step, where the Identity-Aware Proxy (IAP) section appears.

2. Enable the proxy and select AWS ALB

Toggle Identity-Aware Proxy (IAP) on, then set Proxy to AWS ALB. The Expected signer (ALB ARN) field appears below, along with the Mode selector.

Bifrost Identity-Aware Proxy section with AWS ALB selected, showing Mode and Expected signer (ALB ARN) fields

Enable the Identity-Aware Proxy section, choose AWS ALB, and fill in the load balancer ARN.

3. Choose a mode

Select Login only (authenticate against existing roles) or Full (map roles and teams from the token). See Modes above.

4. Fill in the AWS ALB fields

| Field | Value |
| - | - |
| Expected signer (ALB ARN) | The ARN of your load balancer, pinning the token's signer to this specific ALB. Bifrost derives the region and the public-key endpoint from it. |

The Advanced section lets you override the region, supply an explicit public-key base URL (for partitions like GovCloud), override the request header, or change the identity claim - all optional for a standard ALB.

5. Save

Save the provider configuration. Click Verify & Next and complete the wizard.

Identity-Aware Proxy changes on an already-enabled provider - turning IAP on or off, switching the proxy type, or editing the ARN, region, or mode - are hot-reloaded and take effect immediately (and are propagated to peer nodes in a cluster).
