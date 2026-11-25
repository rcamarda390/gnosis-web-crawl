---
title: "Tailscale PAM service accounts: Access an HTTP service with a client service account"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/privileged-access-management/service-accounts.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale PAM service accounts: Access an HTTP service with a client service account."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-service-accounts.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-service-accounts-2.md
---

# Tailscale PAM service accounts

> Source: https://tailscale.com/docs/privileged-access-management/service-accounts.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale PAM service accounts: Access an HTTP service with a client service account.

## Access an HTTP service with a client service account

HTTP services can be accessed programmatically without installing the Tailscale client on the requesting machine. For this use case, create a token for the tag-backed client service account that represents the workload's Tailscale identity.

You don't need to create another service account.

To create the token:

1. Open the [PAM](https://console.tailscale.com/admin/settings/pam) settings page.
2. In the Service accounts section, find the service account corresponding to the Tailscale tag you want to use. Tag-backed identities have the client role.
3. Select the  menu, and select Edit.
4. Select Create token.
5. Enter a name for the token.
6. Select the token lifetime.
7. Select Save.
8. Copy the token.

Pass the token to the HTTP service using the Border0-Token request header, replacing <your-token> with the token that you created.
:

```shell
export BORDER0_TOKEN=<your-token>

curl https://nginx1-demo.border0.io \
  -H "Border0-Token: $BORDER0_TOKEN"
```

Tailscale PAM uses the Border0-Token header instead of the standard Authorization header so that PAM authentication doesn't conflict with authentication headers required by the upstream HTTP application.

The token identifies the request as the corresponding tagged client identity. Creating a token does not grant additional access. Your [tailnet policy file][docs-tailnet-policy-file] still determines which PAM services that identity can use.

## Best practices to protect service account tokens

Service account tokens provide non-human access to PAM resources, so protect them like other privileged credentials.

* Use the least-privileged service account role appropriate for the workload.
* Prefer expiring tokens instead of tokens that never expire.
* Store tokens in a secrets manager or another secure credential store instead of source code or configuration files.
* Create separate service accounts or tokens for separate automation workloads when doing so makes ownership and rotation clearer.
* Remove tokens that are no longer required, and replace a token if you believe it has been exposed.

[docs-tags]: /docs/features/tags

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[xt-border0-terraform-docs]: https://registry.terraform.io/providers/borderzero/border0/latest/docs

[xt-border0-terraform-examples]: https://github.com/borderzero/terraform-examples
