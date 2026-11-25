---
title: "OAuth clients: Tailscale OAuth token endpoint"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/oauth-clients.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use OAuth clients: Tailscale OAuth token endpoint."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-oauth-clients.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-oauth-clients-3.md
---

# OAuth clients

> Source: https://tailscale.com/docs/features/oauth-clients.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OAuth clients: Tailscale OAuth token endpoint.

## Tailscale OAuth token endpoint

The Tailscale OAuth token endpoint is https://api.tailscale.com/api/v2/oauth/token.

Make requests to the Tailscale OAuth token endpoint when you need an API access token. The Tailscale OAuth token endpoint accepts requests that conform to the OAuth 2.0 client credentials grant [request format][xt-rfc-6749-4.4.2], and returns responses that conform to the OAuth 2.0 client credentials grant [response format][xt-rfc-6749-4.4.3].

Requests to the OAuth token endpoint can include scope and tags request parameters, which specify space-delimited lists of requested scopes and [tags][docs-tags], respectively. The OAuth client must have permission to grant the requested scopes and tags. For example, an OAuth client with the all scope (which grants all other scopes as well as all device tags) can request an access token with the devices:core scope and the tag:server tag.

Tags are only relevant for tokens with the devices:core, auth_keys, or all scopes. The OAuth client ignores tags if none of these scopes are present. The tags parameter is not part of the OAuth 2.0 specification, and not all clients might support it.

## OAuth client libraries

Popular programming languages provide OAuth client libraries for using OAuth clients. Here are several:

* Go: clientcredentials [Visit page →][xt-go-oauth2-credentials]
* Node: OAuth2 [Visit page →][xt-gh-node-oauth]
* PHP: ClientCredentials.php [Visit page →][xt-gh-oauth2-client-clientcredentials]
* Ruby: client_credentials.rb [Visit page →][xt-gitlab-oauth2]
* Rust: Client Credentials Grant [Visit page →][xt-rust-auth]

For example, the following Go code shows how to create an OAuth client object that uses your client ID and client secret to generate an API access token for calls to the Tailscale API:

```go
package main

import (
        "context"
        "fmt"
        "io/ioutil"
        "log"
        "os"

        "golang.org/x/oauth2/clientcredentials"
)

func main() {
        var oauthConfig = &clientcredentials.Config{
                ClientID:     os.Getenv("OAUTH_CLIENT_ID"),
                ClientSecret: os.Getenv("OAUTH_CLIENT_SECRET"),
                TokenURL:     "https://api.tailscale.com/api/v2/oauth/token",
        }

        client := oauthConfig.Client(context.Background())
        // Replace example.com with your tailnet ID.
        resp, err := client.Get("https://api.tailscale.com/api/v2/tailnet/example.com/devices")
        if err != nil {
                log.Fatalf("error getting keys: %v", err)
        }

        body, err := ioutil.ReadAll(resp.Body)
        if err != nil {
                log.Fatalf("error reading response body: %v", err)
        }

        fmt.Printf("response: %s", string(body))
}
```

The example requires that you define environment variables OAUTH_CLIENT_ID and OAUTH_CLIENT_SECRET, with their values set to the Client ID and Client secret that you create when you [set up an OAuth client][ar-setting-up-an-oauth-client].

## Verifying you can generate API access tokens

After you [set up an OAuth client][ar-setting-up-an-oauth-client], you can confirm that you can generate API access tokens by making a curl request to the [Tailscale OAuth token endpoint][ar-tailscale-oauth-token-endpoint].

```shell
 curl -d "client_id=${OAUTH_CLIENT_ID}" -d "client_secret=${OAUTH_CLIENT_SECRET}" \
     "https://api.tailscale.com/api/v2/oauth/token"
```

The example requires that you define environment variables OAUTH_CLIENT_ID and OAUTH_CLIENT_SECRET, with their values set to your Client ID and Client secret.

Here's an example response showing the API access token:

```json
{"access_token":"tskey-0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ","token_type":"Bearer","expires_in":3600,"scope":"devices"}
```
