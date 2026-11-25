---
title: "Tailnets API: Limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailnets-api.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnets API: Limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnets-api.md
---

# Tailnets API

> Source: https://tailscale.com/docs/features/tailnets-api.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnets API: Limitations.

## Limitations

* Alpha API endpoints are not considered stable interfaces. Tailscale will communicate with users before making breaking changes.
* These alpha endpoints are not available in the API's Go client, Terraform provider, or Pulumi provider.
* Tailnets created with these API endpoints have no human owner or users. You must use the public API to interact with the tailnet. Future iterations of this feature will remove this limitation.
* Tailnets created with these API endpoints do not appear in the admin console for your organization. Future iterations of this feature will let you choose if these tailnets should appear in the admin console.

[ar-authenticate-api-only]: #authenticate-against-api-only-tailnets

[co-api]: /api

[co-api-create-tailnet]: /api#tag/organizations/POST/organizations/{organization}/tailnets

[co-api-create-key]: /api#tag/keys/POST/tailnet/{tailnet}/keys

[co-api-delete-tailnet]: /api#tag/organizations/DELETE/tailnet/{tailnet}

[co-api-list-tailnets]: /api#tag/organizations/GET/organizations/{organization}/tailnets

[docs-exchange-token]: /docs/features/oauth-clients#verifying-you-can-generate-api-access-tokens

[docs-multiple-tailnets]: /docs/features/multiple-tailnets

[docs-oauth-client]: /docs/features/oauth-clients

[docs-workload-identity-federation]: /docs/features/workload-identity-federation

[docs-workload-identity-federation-token-exchange]: /docs/features/workload-identity-federation#token-exchange-api
