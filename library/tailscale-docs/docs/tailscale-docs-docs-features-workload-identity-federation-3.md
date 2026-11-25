---
title: "Workload identity federation: Exchange workload identity tokens with Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/workload-identity-federation.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Workload identity federation: Exchange workload identity tokens with Tailscale."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation-4.md
---

# Workload identity federation

> Source: https://tailscale.com/docs/features/workload-identity-federation.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload identity federation: Exchange workload identity tokens with Tailscale.

## Exchange workload identity tokens with Tailscale

Workload identity tokens must be exchanged with Tailscale to authenticate and provide a Tailscale access token.

Using workload identity token exchange for authentication is supported natively in:

* The [Tailscale GitHub Action][ar-exchange-github-action]
* The [Tailscale Terraform provider][ar-exchange-terraform-provider]
* [tailscale-client-go-v2][ar-exchange-tailscale-client-go-v2]
* The [Tailscale API][ar-exchange-api]

Workload identity can also be used for [registering new nodes][ar-register-new-nodes-using-workload-identity] in your tailnet.

## Tailscale GitHub Action

Workload identity can be used to authenticate the Tailscale GitHub action by using the oauth-client-id, audience, and tags arguments:

```yaml
- name: Tailscale
  uses: tailscale/github-action@v4
  with:
    oauth-client-id: ${{ secrets.TS_OAUTH_CLIENT_ID }}
    audience: ${{ secrets.TS_AUDIENCE }}
    tags: tag:ci
```

Workload identity federation requires the id-token: write [permission setting][xt-gh-permission-setting] for the workflow:

```yaml
permissions:
  id-token: write # This is required for the tailscale action to request a JWT from GitHub
  # Additional required permissions for your workflow
```

For more information, refer to [GitHub action][xt-github-action].

## Tailscale Terraform provider

Workload identity can be used to authenticate the Tailscale Terraform provider by using the oauth_client_id and id_token provider arguments:

```hcl
provider "tailscale" {
  oauth_client_id = "my_client_id"
  identity_token  = "my_identity_token"
  tailnet         = "example.com"
}
```

For more information, refer to [Tailscale Terraform provider][xt-terraform-tailscale].

## tailscale-client-go-v2

Workload identity can be used to authenticate tailscale-client-go-v2 by supplying a ClientID and IDTokenFunc to tailscale.Client:

```go
package main

import (
	"context"
	"os"

	"tailscale.com/client/tailscale/v2"
)

func main() {
	client := &tailscale.Client{
		Tailnet: os.Getenv("TAILSCALE_TAILNET"),
		Auth: &tailscale.IdentityFederation{
			ClientID: os.Getenv("TAILSCALE_OAUTH_CLIENT_ID"),
			IDTokenFunc: func() (string, error) {
				return os.Getenv("IDENTITY_TOKEN"), nil
            },
		},
	}

	// Example API call
	devices, err := client.Devices().List(context.Background())
}
```

For more information, refer to [tailscale-client-go-v2][xt-tailscale-client-go-v2].

## Token exchange API

The Tailscale token exchange endpoint is https://api.tailscale.com/api/v2/oauth/token-exchange.

Make requests to the Tailscale token exchange endpoint when you need a short-lived Tailscale access token:

```shell
curl -X POST https://api.tailscale.com/api/v2/oauth/token-exchange \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id=<CLIENT_ID>" \
  -d "jwt=<JWT>"
```

* <CLIENT_ID>: The client ID generated when you configured a federated identity in the Tailscale admin console.
* <JWT>: The signed OIDC JWT provided to the workload by the cloud provider.

If the client ID and JWT are valid and match the configured audience, subject, and custom claim rules, Tailscale will return a short-lived API token to use for authenticating the workload to the Tailscale API.

If the short-lived API token expires, you can repeat this step to receive a fresh token.
