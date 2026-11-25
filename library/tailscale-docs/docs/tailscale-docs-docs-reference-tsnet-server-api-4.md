---
title: "tsnet.Server: Server.ListenFunnel"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tsnet-server-api.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsnet.Server: Server.ListenFunnel."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api-5.md
---

# tsnet.Server

> Source: https://tailscale.com/docs/reference/tsnet-server-api.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsnet.Server: Server.ListenFunnel.

## Server.ListenFunnel

This call creates a TLS-wrapped network listener that accepts connections from both your tailnet and the public internet using [Funnel][docs-funnel]. You can use this to expose your services to the public internet.

```go
srv := new(tsnet.Server)
srv.Hostname = "ophion"

ln, err := srv.ListenFunnel("tcp", ":443")
if err != nil {
    log.Fatal(err)
}

log.Fatal(http.Serve(ln, http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
    fmt.Fprintln(w, "Hi there! Welcome to the tailnet!")
})))
```

You can create a Funnel-only listener using tsnet.FunnelOnly():

```go
publicLn, err := srv.ListenFunnel("tcp", ":443", tsnet.FunnelOnly())
if err != nil {
    log.Fatal(err)
}

privateLn, err := srv.ListenTLS("tcp", ":443")
if err != nil {
    log.Fatal(err)
}
```

This lets you have different logic or endpoints exposed within your tailnet and to the general public.

> Note:
>
> This method implicitly calls the Start method if it has not been called already.

## Server.ListenService

ListenService creates a network listener for a [Tailscale Services][docs-tailscale-services] host. This will advertise this node as hosting the Service.

The following [prerequisites][docs-tailscale-services-prerequisites] must be met:

* Approval must be granted by [auto-approval rules][docs-policy-syntax-auto-approvers] or by an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md).
* Service hosts must be [tagged nodes][docs-tags].
* A valid Service host must advertise all ports defined for the Service.

```go
srv := new(tsnet.Server)
srv.Hostname = "atum"

ln, err := srv.ListenService("svc:my-service", tsnet.ServiceModeHTTP{
    HTTPS: true,
    Port:  443,
})
if err != nil {
    log.Fatal(err)
}

log.Printf("Listening on https://%v\n", ln.FQDN)
log.Fatal(http.Serve(ln, http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
    fmt.Fprintln(w, "Hi there! Welcome to the tailnet!")
})))
```

To advertise a Service with multiple ports, run ListenService multiple times.

It is also possible to advertise a Service targeting a reverse proxy. This is useful when the backing server is external to the tsnet application.

```go
import (
    "net/http/httputil"
    "net/url"
)

// targetAddress represents the address of the backing server.
const targetAddress = "1.2.3.4:80"

srv := new(tsnet.Server)
srv.Hostname = "tefnut"

ln, err := srv.ListenService("svc:my-service", tsnet.ServiceModeHTTP{
    HTTPS: true,
    Port:  443,
})
if err != nil {
    log.Fatal(err)
}

log.Printf("Listening on https://%v\n", ln.FQDN)
log.Fatal(http.Serve(ln, httputil.NewSingleHostReverseProxy(&url.URL{
    Scheme: "http",
    Host:   targetAddress,
})))
```

> Note:
>
> This method implicitly calls the Start method if it has not been called already.
