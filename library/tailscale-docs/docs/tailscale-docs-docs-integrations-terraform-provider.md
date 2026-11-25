---
title: "Manage Tailscale resources using Terraform"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/terraform-provider.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Manage Tailscale resources using Terraform."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-terraform-provider-2.md
---

# Manage Tailscale resources using Terraform

> Source: https://tailscale.com/docs/integrations/terraform-provider.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage Tailscale resources using Terraform.

Last validated Jan 30, 2026

[Terraform][xt-terraform] is an infrastructure as code (IaC) tool that lets you deploy infrastructure programmatically. Tailscale maintains the [Tailscale Terraform provider][xt-terraform-tailscale] in the Terraform registry by Tailscale. We recommend using the latest version of the provider.

You can use the Tailscale Terraform provider to:

* Define your [policy file][docs-policy-file] using the [tailscale_acl resource][xt-terraform-tailscale-acls].
* Set [DNS settings][docs-dns], including:
  * Global nameservers using the [tailscale_dns_nameservers resource][xt-terraform-tailscale-dns-nameservers].
  * Restricted nameservers for split DNS, using the [tailscale_dns_search_paths resource][xt-terraform-tailscale-dns-search-paths].
  * [MagicDNS][docs-magicdns] using the [tailscale_dns_preferences resource][xt-terraform-tailscale-dns-preferences].
* Generate an [auth key][docs-auth-keys] (including setting whether it's reusable, ephemeral, pre-authorized, and tagged)
  using the [tailscale_key resource][xt-terraform-tailscale-tailnet-key].
* Manage properties of a device, including:
  * [Device approval][docs-device-approval] using the [tailscale_device_authorization resource][xt-terraform-tailscale-device-auth].
  * [Key expiry][docs-key-expiry] using the [tailscale_device_key resource][xt-terraform-tailscale-device-key].
  * [Tags][docs-tags] using the [tailscale_device_tags resource][xt-terraform-tailscale-device-tags].
  * [Subnet routes][docs-subnets] using the [tailscale_device_subnet_routes resource][xt-terraform-tailscale-device-subnets].

Refer to the [Terraform Provider documentation][xt-terraform-tailscale-docs] for the full list of supported resources.

## Credentials and tailnet configuration

To use Terraform with Tailscale, configure the [Tailscale Terraform provider][xt-terraform-tailscale] with your
Tailscale credentials, which can be a [trust credential](https://console.tailscale.com/admin/settings/trust-credentials) or an [API access token](https://console.tailscale.com/admin/settings/keys).

> Note:
>
> Tailscale recommend that you use a trust credential (an OAuth client or federated identity) because trust credentials are associated with the tailnet, not an individual user, do not expire, and support [scopes][docs-trust-credentials-scopes]. For details, refer to [trust credentials][docs-trust-credentials].

You must also specify your tailnet in the Tailscale Terraform provider configuration. You can provide a dash (-) to reference the default tailnet of the [trust credential][docs-trust-credentials] (or API access token) used as credentials. Using the default tailnet from the credential information is the best option for most users. Alternatively, you can specify your [tailnet ID][docs-tailnet-name-tailnet-id]. You can find your tailnet ID in the [General](https://console.tailscale.com/admin/settings/general) page of the admin console.

> Note:
>
> It is not recommended to store sensitive information, such as an OAuth client or API access token, in source control. Instead, use an environment variable or a secrets manager.

Use the default variables TAILSCALE_OAUTH_CLIENT_ID, TAILSCALE_OAUTH_CLIENT_SECRET, and TAILSCALE_TAILNET to provide your credentials and tailnet organization name to the Tailscale Terraform provider. Alternatively, refer to the Terraform documentation for [setting values with variables][xt-hashicorp-values-with-variables].

If you are using a federated identity instead of an OAuth client, use the default TAILSCALE_IDENTITY_TOKEN variable instead of TAILSCALE_OAUTH_CLIENT_SECRET.

## Credentials and tailnet configuration (cont. 1)

If you are using an API access token instead of an OAuth client, use the default TAILSCALE_API_KEY variable instead of TAILSCALE_OAUTH_CLIENT_ID and TAILSCALE_OAUTH_CLIENT_SECRET.
