---
title: "Tailscale PAM service accounts: Service account roles"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/privileged-access-management/service-accounts.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale PAM service accounts: Service account roles."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-service-accounts.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-service-accounts-3.md
---

# Tailscale PAM service accounts

> Source: https://tailscale.com/docs/privileged-access-management/service-accounts.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale PAM service accounts: Service account roles.

## Service account roles

Select the least-privileged role that provides the access your automation requires.

| Role                | Permissions                                                                                                                                   |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Administrator   | Full read-write access to the Border0 API used by Tailscale PAM.                                                                              |
| Member          | Manage services, connectors, and policies, and view other PAM resources. Does not provide access to organization settings or user management. |
| Service Manager | Manage services and connectors only.                                                                                                          |
| Read Only       | View PAM resources without making changes.                                                                                                    |

These roles determine what the service account can do through the Border0 API used by Tailscale PAM.

For automation such as Terraform, choose the narrowest role that covers the resources managed by your configuration.

## Create a service account token

After creating the service account, create a token that your application can use to authenticate to the Border0 API used by Tailscale PAM.

To create a token:

1. Open the [PAM](https://console.tailscale.com/admin/settings/pam) settings page.
2. In the Service accounts section, find the service account, select the  menu, and select Edit.
3. Select Create token.
4. Enter a name for the token.
5. Select the token lifetime.
6. Select Save.
7. Copy the token and store it securely.

Treat service account tokens as secrets. The token inherits the permissions of its service account.

When possible, use an expiring token and choose the shortest lifetime that works for your automation.

## Use a service account with the Tailscale PAM API

Tailscale PAM currently uses the Border0 API at https://api.border0.com for programmatic management. Authentication for this API is separate from authentication for the Tailscale API.

Use the token created for your PAM service account to authenticate API requests.

For example:

```shell
curl https://api.border0.com/api/v1/connectors \
  -H "accept: application/json" \
  -H "Authorization: <your-token>"
```

Replace <your-token> with the token that you created.

The permissions available to the application are determined by the role assigned to the service account.

## Use Terraform with Tailscale PAM

You can use the Border0 Terraform provider to manage Tailscale PAM resources as infrastructure as code.

Create a PAM service account with the permissions required by your Terraform configuration, create a token for that service account, and use the token to authenticate the provider.

Refer to the following resources for provider configuration and examples:

* [Border0 Terraform provider documentation][xt-border0-terraform-docs]
* [Border0 Terraform examples][xt-border0-terraform-examples]

The Terraform provider and examples currently use Border0 API and resource terminology. For example, resources that appear as services of the Tailscale admin console might be called sockets in the Terraform provider.
