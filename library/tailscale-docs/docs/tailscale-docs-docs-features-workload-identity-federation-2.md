---
title: "Workload identity federation: Configure federated identities in the admin console"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/workload-identity-federation.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Workload identity federation: Configure federated identities in the admin console."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation-3.md
---

# Workload identity federation

> Source: https://tailscale.com/docs/features/workload-identity-federation.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload identity federation: Configure federated identities in the admin console.

## Configure federated identities in the admin console

To configure federated identities in the Tailscale admin console:

1. Open the [Trust credentials](https://console.tailscale.com/admin/settings/trust-credentials) page of the admin console.
2. Select the Credential button.
3. Select OpenID Connect.
4. Select an Issuer from the dropdown. Common cloud providers are included in the dropdown, but any infrastructure provider that supports OIDC for workload identity federation can be used if Custom issuer is selected.
   1. Enter the Issuer URL for the cloud provider's OIDC issuer if using a Custom issuer.
5. Enter the Subject. This value determines the attributes of the workload that must match to successfully receive a Tailscale API token. Find the syntax of the subject (sub) claims for common cloud providers in the [common cloud provider token formats][ar-common-cloud-provider-token-formats] section.
6. (Optional) Add additional Custom claims to further narrow access. Explore token claims for common cloud providers in the [common cloud provider token formats][ar-common-cloud-provider-token-formats] section.
7. Select the relevant read and write scopes from the list and select Generate credential.
8. Copy the Client ID and Audience (aud claim). These are not secrets and will be visible in the admin console.

#### Retrieve the Client ID in the admin console

If you need to copy the Client ID at a later point in time, you can visit the admin console.

1. Open the [Trust credentials](https://console.tailscale.com/admin/settings/trust-credentials) page of the admin console.

2. Use the Search and optionally the Filters functionality to find the federated identity you are interested in.

   * Searching by tag may be useful.
   * Setting the Filters value to Client type and selecting OIDC may also be useful.

3. Either select the arrow toggle to expand the row or select the  menu and select View or Edit.

4. Select the clipboard icon to copy the Client ID.

## Configure federated identities using the Tailscale Terraform provider

To configure federated identities using the Tailscale Terraform provider with the tailscale_federated_identity resource:

```hcl
resource "tailscale_federated_identity" "example_federated_identity" {
  description = "Example federated identity"
  scopes      = ["auth_keys", "devices:core"]
  tags        = ["tag:test"]
  issuer      = "https://example.com"
  subject     = "example-sub-*"
  custom_claim_rules = {
    repo_name = "example-repo-name"
  }
}
```

For more information, refer to the [Tailscale Terraform provider documentation][xt-terraform-tailscale-federated-identity-resource].

## Configure federated identities using tailscale-client-go-v2

To configure federated identities using tailscale-client-go-v2:

```go
package main

import (
	"context"
	"os"

	"tailscale.com/client/tailscale/v2"
)

func main() {
	client := &tailscale.Client{
		// Client configuration
	}

	req := tailscale.CreateFederatedIdentityRequest {
		Description: "Example federated identity",
		Scopes:  []string{"auth_keys", "devices:core"},
		Tags:    []string{"tag:test"},
		Subject: "example-sub-*",
		CustomClaimRules: map[string]string{
			"repo_name": "example-repo-name",
		},
	}

	federatedIdentity, err := client.Keys().CreateFederatedIdentity(context.Background(), req)
}
```

For more information, refer to [tailscale-client-go-v2][xt-tailscale-client-go-v2].

## Configure federated identities using the Tailscale API

To configure federated identities using the Tailscale API with the https://api.tailscale.com/api/v2/tailnet/-/keys endpoint:

```shell
curl -X POST https://api.tailscale.com/api/v2/tailnet/-/keys \
  -H "Content-Type: application/json" \
  -d   '{
  "keyType": "federated",
  "description": "Example federated identity",
  "scopes": [
    "auth_keys",
    "devices:core"
  ],
  "tags": [
    "tag:test"
  ],
  "issuer": "https://example.com",
  "subject": "example-sub-*",
  "customClaimRules": {
    "repo_name": "example-repo-name",
  }'
```

For more information, refer to [endpoint API][co-api-post-keys].
