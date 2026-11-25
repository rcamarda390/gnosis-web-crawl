---
title: "tsnet.Server: Server.ListenSSH"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tsnet-server-api.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsnet.Server: Server.ListenSSH."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api-6.md
---

# tsnet.Server

> Source: https://tailscale.com/docs/reference/tsnet-server-api.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsnet.Server: Server.ListenSSH.

## Server.ListenSSH

ListenSSH creates a listener that accepts [Tailscale SSH][docs-tailscale-ssh] connections from your tailnet on the given address. The returned [net.Listener][xt-go-net-listener] yields connections that carry the connecting peer's Tailscale identity.

SSH support is not linked into tsnet by default. To enable it, add a blank import of the tailscale.com/feature/ssh package to your program. Without this import, ListenSSH returns an error.

```go
import _ "tailscale.com/feature/ssh"
```

Basic applications can use the returned connections as a plain [net.Conn][xt-go-net-conn]. Applications that need richer SSH semantics, such as PTY information or signals, can type-assert each connection to *tailssh.Session.

```go
srv := new(tsnet.Server)
srv.Hostname = "shion"

ln, err := srv.ListenSSH(":22")
if err != nil {
    log.Fatal(err)
}
defer ln.Close()
```

Connections returned by the listener are [net.Conn][xt-go-net-conn] values. Applications that need SSH-specific information can type-assert each accepted connection to *tailssh.Session (from tailscale.com/ssh/tailssh), which exposes methods such as User() and Pty():

```go
import "tailscale.com/ssh/tailssh"

for {
    conn, err := ln.Accept()
    if err != nil {
        log.Fatal(err)
    }
    if s, ok := conn.(*tailssh.Session); ok {
        // SSH-specific data is now available, for example:
        log.Printf("SSH connection from user %s", s.User())
    }
}
```

> Note:
>
> This method implicitly calls the Start method if it has not been called already.

## Server.ListenPacket

ListenPacket creates a UDP listener in your tailnet. It returns a [net.PacketConn][xt-go-net-packetconn]. The network must be udp, udp4, or udp6, and the address must be of the form ip:port with the IP specified. To listen on the node's own address, get it from TailscaleIPs after the server starts.

```go
import "net"

srv := new(tsnet.Server)
srv.Hostname = "rei"
if err := srv.Start(); err != nil {
    log.Fatal(err)
}

ip4, _ := srv.TailscaleIPs()
pc, err := srv.ListenPacket("udp", net.JoinHostPort(ip4.String(), "9000"))
if err != nil {
    log.Fatal(err)
}
defer pc.Close()
```

## Server.Dial

This call lets you create outgoing connections to nodes in your tailnet. You can treat the resulting connections like any other [network connection][xt-go-net-conn] in Go.

```go
srv := new(tsnet.Server)
srv.Hostname = "gaga"

conn, err := srv.Dial(r.Context(), "tcp", "yourmachine:80")
if err != nil {
    log.Fatal(err)
}
```

If [MagicDNS][docs-magicdns] is enabled, you can use MagicDNS names instead of full DNS names. For example, yourmachine.tail-scale.ts.net.

> Note:
>
> This method implicitly calls the Start method if it has not been called already.

## Server.HTTPClient

This is a convenience wrapper that lets you create a [HTTP client][xt-go-client] preconfigured to make outgoing connections in your tailnet.

```go
srv := new(tsnet.Server)
srv.Hostname = "looker"

cli := srv.HTTPClient()

resp, err := cli.Get("http://yourmachine/hello")
if err != nil {
    log.Fatal(err)
}
```

> Note:
>
> This method does not implicitly call the Start method if it has not been called already, but when you make any HTTP requests with that client, it will be called at time of use. In the above example, the Start method will be called when cli.Get("http://yourmachine/hello") is called.
