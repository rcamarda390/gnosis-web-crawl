---
title: "tsidp configuration: TSIDP\\_PORT"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tsidp-configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsidp configuration: TSIDP\\_PORT."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsidp-configuration.md
---

# tsidp configuration

> Source: https://tailscale.com/docs/reference/tsidp-configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsidp configuration: TSIDP\_PORT.

## TSIDP\_PORT

Port to listen on.

If not set, tsidp uses the -port CLI flag.

```shell
TSIDP_PORT=<port>
```

## TSIDP\_LOCAL\_PORT

Local port, localhost:<port>, to listen on. Useful for development and testing.

If not set, tsidp uses the -local-port CLI flag.

```shell
TSIDP_LOCAL_PORT=<port>
```

## TSIDP\_USE\_FUNNEL

Whether to use [Tailscale Funnel][docs-tailscale-funnel] to make tsidp available on the public internet so it works with Software as a Service (SaaS) products.

If not set, tsidp uses the -funnel CLI flag.

```shell
TSIDP_USE_FUNNEL=1
```

## TSIDP\_ENABLE\_STS

Whether to enable OAuth token exchange using the [RFC 8693][xt-rfc-8693] OAuth 2.0 Token Exchange protocol.

If not set, tsidp uses the -enable-sts CLI flag.

```shell
TSIDP_ENABLE_STS=1
```

## TSIDP\_LOG

The logging level. Can be one of: debug, info, warn, error.

If not set, tsidp uses the -log CLI flag.

```shell
TSIDP_LOG=<level>
```

## TSIDP\_DEBUG\_TSNET

Enable debug level logging with tsnet connection. Useful during development.

If not set, tsidp uses the -debug-tsnet CLI flag.

```shell
TSIDP_DEBUG_TSNET=1
```

## TSIDP\_DEBUG\_ALL\_REQUESTS

Print all requests and responses. Useful during development.

If not set, tsidp uses the -debug-all-requests CLI flag.

```shell
TSIDP_DEBUG_ALL_REQUESTS=1
```

## TS\_AUTHKEY

Key for registering a tsidp instance as a new device in your tailnet. This can be an [auth key][docs-auth-keys] or an [OAuth client][docs-oauth-clients] secret. If omitted, a Tailscale login URL will be printed for manual login.

There is no corresponding tsidp CLI flag.

```shell
TS_AUTHKEY=<auth-key>
```

## TS\_ADVERTISE\_TAGS

Comma-separated set of [tags][docs-tags] to advertise for the tsidp instance. For example: "tag:tsidp,tag:server". Optional, but required when using OAuth client secrets.

There is no corresponding tsidp CLI flag.

```shell
TS_ADVERTISE_TAGS=<tags>
```

[ar-tsidp-configuration-flags]: #tsidp-configuration-flags

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-oauth-clients]: /docs/features/oauth-clients

[docs-tags]: /docs/features/tags

[docs-tailscale-funnel]: /docs/features/tailscale-funnel

[docs-tailscaled]: /docs/reference/tailscaled

[docs-tsidp]: /docs/features/tsidp

[docs-tsnet]: /docs/features/tsnet

[xt-rfc-8693]: https://www.rfc-editor.org/rfc/rfc8693.html
