---
title: "tsnet.Server: Server.ClientSecret"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tsnet-server-api.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsnet.Server: Server.ClientSecret."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api-3.md
---

# tsnet.Server

> Source: https://tailscale.com/docs/reference/tsnet-server-api.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsnet.Server: Server.ClientSecret.

## Server.ClientSecret

If you pass an [OAuth client][docs-oauth-client] secret in ClientSecret, tsnet will use it to obtain an auth key from the control plane. You can also pass the client secret in the TS_CLIENT_SECRET environment variable. The OAuth client needs to have auth_keys write scope in order for this to work.

To use OAuth client authentication, you must pass at least one tag for the tsnet server in AdvertiseTags.

```go
tsClientSecret := flag.String("ts-client-secret", "", "Tailscale OAuth client secret")
tsAdvertiseTags := flag.String("ts-advertise-tags", "", "Comma-separated list of tags to advertise")

flag.Parse()

srv := new(tsnet.Server)
srv.ClientSecret = *tsClientSecret
srv.AdvertiseTags = strings.Split(*tsAdvertiseTags, ",")
```

## Server.ClientID and Server.IDToken

With [workload identity federation][docs-workload-identity-federation], tsnet can use an OpenID Connect (OIDC) token from a cloud-hosted infrastructure provider like Microsoft Azure, Google Cloud Platform, or GitHub Actions to authenticate with the control plane and request an auth key for the server.

You need to set up a [federated identity][docs-workload-identity-federation-get-started] to establish the trust relationship between the OIDC issuer and Tailscale and grant it the auth_keys write scope. You can then start your tsnet server with the client ID of the federated identity in ClientID and an OIDC token from the cloud provider in IDToken. Alternatively, you can set them with the environment variables TS_CLIENT_ID and TS_ID_TOKEN. This will prompt tsnet to exchange them for an auth key.

Instead of supplying IDToken yourself, you can set Audience (or the TS_AUDIENCE environment variable). tsnet then requests the ID token from the cloud provider on your behalf before exchanging it for an auth key. For details, refer to [automatic cloud token discovery and exchange][docs-workload-identity-federation-auto].

Workload identity federation is not linked into tsnet by default, to keep cloud-provider dependencies out of programs that don't use it. To enable it, add a blank import of the tailscale.com/feature/identityfederation package to your program:

```go
import _ "tailscale.com/feature/identityfederation"
```

Without this import, tsnet ignores ClientID, IDToken, and Audience, and continues to the next authentication method.

To use workload identity authentication, you must pass at least one tag for the tsnet server in AdvertiseTags.

## Server.ClientID and Server.IDToken (cont. 1)

```go
tsClientID := flag.String("ts-client-id", "", "Tailscale federated identity client ID")
tsIDToken := flag.String("ts-id-token", "", "ID token issued by OIDC provider")
tsAdvertiseTags := flag.String("ts-advertise-tags", "", "Comma-separated list of tags to advertise")

flag.Parse()

srv := new(tsnet.Server)
srv.ClientID = *tsClientID
srv.IDToken = *tsIDToken
srv.AdvertiseTags = strings.Split(*tsAdvertiseTags, ",")
```

## Server.AdvertiseTags

AdvertiseTags specifies tags from the tailnet's ACL policy that should be applied to this node.

```go
tsAdvertiseTags := flag.String("ts-advertise-tags", "", "Comma-separated list of tags to advertise")

flag.Parse()

srv := new(tsnet.Server)
srv.AdvertiseTags = strings.Split(*tsAdvertiseTags, ",")
```

## Server.ControlURL

By default, tsnet connects to Tailscale's coordination server. Set ControlURL to point at a different coordination server, such as a self-hosted one. If ControlURL is empty, tsnet uses the TS_CONTROL_URL environment variable, and falls back to the Tailscale default if that is also empty.

```go
srv := new(tsnet.Server)
srv.ControlURL = "https://control.example.com"
```
