---
title: "Manage Tailscale resources using Terraform: Environment variables"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/terraform-provider.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Manage Tailscale resources using Terraform: Environment variables."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-terraform-provider.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-terraform-provider-3.md
---

# Manage Tailscale resources using Terraform

> Source: https://tailscale.com/docs/integrations/terraform-provider.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage Tailscale resources using Terraform: Environment variables.

## Environment variables

You can store most information as environment variables in Terraform. Tailscale uses environment variables for the following configuration settings:

| Setting                                         | Description                                                                                                                                                                                                                                                         | Environment variable        |
| --------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| api_key (String, Sensitive)                       | The API key to use for authenticating requests to the API. Conflicts with 'TAILSCALE_OAUTH_CLIENT_ID' and 'TAILSCALE_OAUTH_CLIENT_SECRET'.                                                                                                                          | TAILSCALE_API_KEY             |
| base_url (String)                                 | The base URL of the Tailscale API. Defaults to https://api.tailscale.com.                                                                                                                                                                                             | TAILSCALE_BASE_URL            |
| TAILSCALE_OAUTH_CLIENT_ID (String)                | The OAuth application or federated identity's ID when using OAuth client credentials or workload identity federation. If set, then either 'TAILSCALE_OAUTH_CLIENT_SECRET' or 'TAILSCALE_IDENTITY_TOKEN' must also be set, but not both. Conflicts with 'api_key'. | TAILSCALE_OAUTH_CLIENT_ID     |

## Environment variables (cont. 1)

| Setting                                         | Description                                                                                                                                                                                                                                                         | Environment variable        |
| --------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| TAILSCALE_OAUTH_CLIENT_SECRET (String, Sensitive) | The OAuth application's secret when using OAuth client credentials. If set, 'TAILSCALE_OAUTH_CLIENT_ID' must also be set. Conflicts with 'api_key' and 'identity_token'.                                                                                          | TAILSCALE_OAUTH_CLIENT_SECRET |
| TAILSCALE_IDENTITY_TOKEN (String, Sensitive)      | The JWT identity token to exchange for a Tailscale API token when using a federated identity. Conflicts with 'api_key' and 'client_secret'.                                                                                                                         | TAILSCALE_OAUTH_CLIENT_SECRET |
| tailnet (String)                                  | The [tailnet ID][docs-tailnet-name-tailnet-id] to perform actions in.                                                                                                                                                                                                   | TAILSCALE_TAILNET             |

## Migrate from the community-contributed Terraform provider

If you previously used the community-contributed Terraform provider, and now want to use the provider managed and published by Tailscale, update the source argument in your Terraform configuration. That is, update source = "davidsbond/tailscale" to source = "tailscale/tailscale".
