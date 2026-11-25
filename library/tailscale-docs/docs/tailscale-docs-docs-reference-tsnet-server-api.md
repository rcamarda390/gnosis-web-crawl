---
title: "tsnet.Server"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tsnet-server-api.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsnet.Server."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tsnet-server-api-2.md
---

# tsnet.Server

> Source: https://tailscale.com/docs/reference/tsnet-server-api.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsnet.Server.

Last validated Jul 7, 2026

The [tsnet package][xt-go-tailscale-tsnet] provides the ability for Go programs to programmatically access a Tailscale network (known as a tailnet). A Go program using tsnet can connect to your tailnet as though it were a separate computer. You can also use tsnet to run multiple services with different confidentiality levels on the same machine. For example, you can create a support tool separate from a data analytics tool, without having to run them on multiple servers or virtual machines. The only way that the tools could be accessed is over Tailscale, so there's no way to get into them from outside your tailnet.

[tsnet.Server][xt-go-tailscale-tsnet-server] provides the primary means of interacting with a tailnet, and contains all the state for your program's connection to Tailscale. Use tsnet.Server to provide your Go program with its own IP address, DNS name, and the ability to grab its own HTTPS certificate. This lets you listen on privileged ports like the HTTP and HTTPS ports without having to run your service as root. tsnet.Server builds on the Go standard library HTTP functionality to give you the ability to make HTTP requests and an HTTP server to handle HTTP requests, in the context of your tailnet.

If you use tsnet.Server without any arguments, it uses default settings until you modify a setting in a subsequent Server call.

```go
srv := new(tsnet.Server)
if err := srv.Start(); err != nil {
    log.Fatalf("can't start tsnet server: %v", err)
}
defer s.Close()
```

You can change settings for a tsnet.Server instance up until you run any methods on it. The following sections show which settings you can change.

## Server.Hostname

This setting lets you control the host name of your program in your tailnet. By default, this will be the name of your program, such as foo for a program stored at /usr/local/bin/foo. You can also override this by setting the Hostname field:

```go
srv := new(tsnet.Server)
srv.Hostname = "kirito"
```

## Server.Dir

This setting lets you control the directory that the tsnet.Server stores data in persistently. By default,tsnet will store data in your [user configuration directory][xt-go-user-config-dir] based on the name of the binary. Note that this folder must already exist or tsnet calls will fail.

Here is how to override this to store data in /data/tsnet:

```go
dir := filepath.Join("/data", "tsnet")

if err := os.MkdirAll(dir, 0700); err != nil {
    log.Fatal(err)
}

srv := new(tsnet.Server)
srv.Dir = dir
```

You can have as many tsnet.Server instances as you want per OS process, but you will need to change the state directory if this is the case:

```go
baseDir := "/data"
var servers []*tsnet.Server
for _, hostname := range []string{"ichika", "nino", "miku", "yotsuba", "itsuki"} {
    os.MkdirAll(filepath.Join(baseDir, hostname), 0700)
    srv := &tsnet.Server{
        Hostname: hostname,
        AuthKey: os.Getenv("TS_AUTHKEY"),
        Ephemeral: true,
        Dir: filepath.Join(baseDir, hostname),
    }
    if err := srv.Start(); err != nil {
        log.Fatalf("can't start tsnet server: %v", err)
    }
    servers = append(servers, srv)
}
```

## Server.Ephemeral

This setting lets you control whether the node should be registered as an [ephemeral node][docs-ephemeral-nodes]. Ephemeral nodes are automatically cleaned up after they disconnect from the control plane. This is useful when using tsnet in serverless environments or when facts and circumstances forbid you from using persistent state.

```go
srv := new(tsnet.Server)
srv.Ephemeral = true
```

## Server.AuthKey

This setting lets you set an [auth key][docs-auth-keys] so that your program will automatically authenticate with the Tailscale control plane. By default it pulls from the environment variable TS_AUTHKEY, but you can set your own logic like this:

```go
tsAuthKey := flag.String("ts-authkey", "", "Tailscale authkey")

flag.Parse()

srv := new(tsnet.Server)
srv.AuthKey = *tsAuthKey
```

This will set the auth key to the value of the flag --ts-authkey.
