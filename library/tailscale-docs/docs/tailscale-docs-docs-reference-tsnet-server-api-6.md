---
title: "tsnet.Server: Server.LocalClient"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tsnet-server-api.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsnet.Server: Server.LocalClient."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api-5.md
---

# tsnet.Server

> Source: https://tailscale.com/docs/reference/tsnet-server-api.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsnet.Server: Server.LocalClient.

## Server.LocalClient

When you install Tailscale on a computer normally, you can make changes to its configuration using the tailscale command line tool. tsnet doesn't offer the ability to use the tailscale command line tool to change its configuration, but you can use the [local.Client][xt-go-tailscale-local-client] to make all the same changes. The tailscale command line tool is built on the back of the local.Client type.

One common way to use this is to look up identity information for incoming connections in an HTTP server:

```go
s := new(tsnet.Server)
s.Hostname = "aran"
defer s.Close()

ln, err := s.Listen("tcp", ":80")
if err != nil {
    log.Fatal(err)
}
defer ln.Close()

lc, err := s.LocalClient()
if err != nil {
    log.Fatal(err)
}

log.Fatal(http.Serve(ln, http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
    who, err := lc.WhoIs(r.Context(), r.RemoteAddr)
    if err != nil {
        http.Error(w, err.Error(), 500)
        return
    }
    fmt.Fprintf(w, "<html><body><h1>Hello, world!</h1>\n")
    fmt.Fprintf(w, "<p>You are <b>%s</b> from <b>%s</b> (%s)</p>",
        html.EscapeString(who.UserProfile.LoginName),
        html.EscapeString(firstLabel(who.Node.ComputedName)),
        r.RemoteAddr)
        })))
```

The who value is of type [apitype.WhoIsResponse][xt-go-tailscale-whois]. Depending on your jurisdiction's definition of personally-identifying information, this may contain personally-identifying information.

> Note:
>
> This method implicitly calls the Start method if it has not been called already.

## Server.TailscaleIPs

TailscaleIPs returns the node's IPv4 and IPv6 Tailscale IP addresses. If the node has not yet joined a tailnet, the returned addresses are not valid, which you can check with [netip.Addr.IsValid][xt-go-netip-isvalid].

```go
ip4, ip6 := srv.TailscaleIPs()
log.Printf("IPv4: %v, IPv6: %v", ip4, ip6)
```

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-enabling-https]: /docs/how-to/set-up-https-certificates

[docs-ephemeral-nodes]: /docs/features/ephemeral-nodes

[docs-funnel]: /docs/features/tailscale-funnel

[docs-magicdns]: /docs/features/magicdns

[docs-oauth-client]: /docs/features/oauth-clients

[docs-policy-syntax-auto-approvers]: /docs/reference/syntax/policy-file#auto-approvers

[docs-tags]: /docs/features/tags

[docs-tailscale-services-prerequisites]: /docs/features/tailscale-services#prerequisites

[docs-tailscale-services]: /docs/features/tailscale-services

[docs-tailscale-ssh]: /docs/features/tailscale-ssh

[docs-workload-identity-federation-auto]: /docs/features/workload-identity-federation#automatic-cloud-token-discovery-and-exchange

[docs-workload-identity-federation-get-started]: /docs/features/workload-identity-federation#set-up-a-federated-identity

[docs-workload-identity-federation]: /docs/features/workload-identity-federation

[xt-go-client]: https://pkg.go.dev/net/http#Client

[xt-go-flag-bool]: https://pkg.go.dev/flag#Bool

[xt-go-ipnstate-status]: https://pkg.go.dev/tailscale.com/ipn/ipnstate#Status

[xt-go-log-printf]: https://pkg.go.dev/log#Printf

[xt-go-net-conn]: https://pkg.go.dev/net#Conn

[xt-go-net-listener]: https://pkg.go.dev/net#Listener

[xt-go-net-packetconn]: https://pkg.go.dev/net#PacketConn

[xt-go-netip-isvalid]: https://pkg.go.dev/net/netip#Addr.IsValid

[xt-go-tailscale-local-client]: https://pkg.go.dev/tailscale.com/client/local#Client

[xt-go-tailscale-tsnet-server]: https://pkg.go.dev/tailscale.com/tsnet#Server

[xt-go-tailscale-tsnet]: https://pkg.go.dev/tailscale.com/tsnet

## Server.TailscaleIPs (cont. 1)

[xt-go-tailscale-whois]: https://pkg.go.dev/tailscale.com/client/tailscale/apitype#WhoIsResponse

[xt-go-user-config-dir]: https://golang.org/pkg/os/#UserConfigDir
