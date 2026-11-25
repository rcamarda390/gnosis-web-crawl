---
title: "Tailscale PAM service accounts"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/privileged-access-management/service-accounts.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale PAM service accounts."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-service-accounts-2.md
---

# Tailscale PAM service accounts

> Source: https://tailscale.com/docs/privileged-access-management/service-accounts.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale PAM service accounts.

Last validated Aug 13, 2026

> Note: Tailscale PAM is currently in beta.

Service accounts are machine identities that let AI agents and applications interact with Tailscale PAM.

You can use service accounts for two primary purposes:

* Manage Tailscale PAM programmatically: Create a service account and token for automation that uses the Tailscale PAM API, such as Terraform or scripts that manage services, connectors, policies, or session data.
* Access an HTTP service without the Tailscale client: Tailscale [tags][docs-tags] are represented in PAM as client service accounts. You can create a token for one of these identities when a workload needs clientless access to an HTTP service.

> Note:
>
> Programmatic management of Tailscale PAM currently uses the Border0 API at https://api.border0.com, not the Tailscale API. As a result, you need a separate Tailscale PAM service account and token for API access.

For other machine-to-machine access to PAM services, use a tagged device running Tailscale. Tailscale tags provide identities for non-user devices and let you control their access through your tailnet policy.

## Service accounts and Tailscale tags

Tailscale PAM automatically represents each Tailscale tag as a service account with the client role. You can find these identities in the [PAM](https://console.tailscale.com/admin/settings/pam) settings page of the admin console, under Service accounts.

You don't need to create a PAM service account for a tagged device. If the workload has the Tailscale client installed, use its tag identity to access PAM services.

A token is only needed for a tag-backed client service account when a workload programmatically accesses an HTTP service without the Tailscale client. Other PAM service types do not require a service account token.

| Use case                                                       | Identity                            | PAM token required |
| -------------------------------------------------------------- | ----------------------------------- | ------------------ |
| Manage PAM resources with Terraform or another automation tool | PAM service account                 | Yes                |
| Access PAM services from a machine running Tailscale           | Tagged Tailscale device             | No                 |
| Access an HTTP service without the Tailscale client            | Tag-backed client service account | Yes                |

The client role lets the identity act as a client of PAM services. It doesn't provide permission to manage PAM configuration, and the identity must still be allowed to access the target service by your [tailnet policy file][docs-tailnet-policy-file].

## Create a service account for API access

Create a service account when an application, script, or automation tool needs to manage Tailscale PAM resources programmatically.

For example, you can use a service account with Terraform to create and manage PAM services, connectors, and policies. Tailscale PAM currently uses the [Border0 Terraform provider][xt-border0-terraform-docs] for this workflow.

To create a service account:

1. Open the [PAM](https://console.tailscale.com/admin/settings/pam) settings page.
2. In the Service accounts section, select Add service account.
3. Enter a Name for the service account.
4. (Optional) Enter a description.
5. Select the role that provides the permissions required by your automation.
6. Select Add service account.

For Terraform configurations that manage services and connectors, use the Member role. For more limited automation, select a more restrictive role when possible.
