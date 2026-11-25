---
title: "tsnet.Server: Server.Logf"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tsnet-server-api.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsnet.Server: Server.Logf."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api-4.md
---

# tsnet.Server

> Source: https://tailscale.com/docs/reference/tsnet-server-api.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsnet.Server: Server.Logf.

## Server.Logf

This setting lets you override the logging logic for each tsnet instance. By default this will output everything to the [log.Printf][xt-go-log-printf] function, which can get spammy. To disable all tsnet logs, you can use a value like this:

```go
srv := &tsnet.Server{
    Logf: func(string, ...any) { },
}
```

When you need the logs, for example when debugging, use a [command line flag][xt-go-flag-bool] to enable logging:

```go
tsnetVerbose := flag.Bool("tsnet-verbose", false, "if set, verbosely log tsnet information")
hostname := flag.String("tsnet-hostname", "hikari", "hostname to use in the tailnet")

srv := &tsnet.Server{
    Hostname: *hostname,
    Logf: func(string, ...any) { },
}

if *tsnetVerbose {
    srv.Logf = log.New(os.Stderr, fmt.Sprintf("[tsnet:%s] ", *hostname), log.LstdFlags).Printf
}
```

This will prefix all tsnet log lines with the prefix [tsnet:<hostname>], which can be useful when trying to debug issues.

## Server.Start

Once you are done changing your settings, you start the connection to your tailnet using the Start method:

```go
srv := new(tsnet.Server)

if err := srv.Start(); err != nil {
    log.Fatal(err)
}
defer srv.Close()
```

> Note:
>
> Most of the other tsnet calls implicitly call Start if it has not been called already.

Be sure to close the server instance at some point. It will stay open until either the OS process ends or the server is explicitly closed:

```go
defer srv.Close()
```

## Server.Up

Up starts the server, like Start, but also blocks until the node is connected and running in your tailnet. On success it returns the node's [status][xt-go-ipnstate-status], including a Tailscale IP address. Use it when your program needs the node to be reachable before it continues.

```go
srv := new(tsnet.Server)
srv.Hostname = "noa"

status, err := srv.Up(context.Background())
if err != nil {
    log.Fatal(err)
}
log.Printf("running at %v", status.TailscaleIPs)
```

## Server.Close

This call releases all resources associated with the tsnet server. Any calls to the server after this call will fail. All socket connections will be closed. All listeners will be closed. The node will not respond to ping messages. It is the same as turning off Tailscale on a machine in your tailnet.

Create your tsnet instances in your main function and then use defer to clean them up:

```go
srv := new(tsnet.Server)

if err := srv.Start(); err != nil {
    log.Fatal(err)
}
defer srv.Close()
```

## Server.Listen

This call creates a network listener in your tailnet. It returns a [net.Listener][xt-go-net-listener] that returns connections from your tailnet.

```go
srv := new(tsnet.Server)
srv.Hostname = "tadaima"

ln, err := srv.Listen("tcp", ":80")
if err != nil {
    log.Fatal(err)
}

log.Fatal(http.Serve(ln, http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
    fmt.Fprintln(w, "Hi there! Welcome to the tailnet!")
})))
```

> Note:
>
> This method implicitly calls the Start method if it has not been called already.

## Server.ListenTLS

This call creates a TLS-wrapped network listener in your tailnet. It returns a [net.Listener][xt-go-net-listener] that wraps every incoming connection with TLS using the [Let's Encrypt][docs-enabling-https] support Tailscale offers. You can use this to create HTTPS services:

```go
srv := new(tsnet.Server)
srv.Hostname = "aegis"

ln, err := srv.ListenTLS("tcp", ":443")
if err != nil {
    log.Fatal(err)
}

log.Fatal(http.Serve(ln, http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
    fmt.Fprintln(w, "Hi there! Welcome to the tailnet!")
})))
```

> Note:
>
> This method implicitly calls the Start method if it has not been called already.
