---
title: "Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 4: Create a basic tsnet app"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 4: Create a basic tsnet app."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-5.md
---

# Connect GitHub CI/CD workflows to private infrastructure without public exposure

> Source: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 4: Create a basic tsnet app.

## Step 4: Create a basic tsnet app

For demonstration purposes, let's create a basic "Hello, world!" Go application that uses tsnet. The [tsnet library][docs-tsnet] lets you embed Tailscale functionality inside a Go program. For more detailed steps, refer to the instructions in [Hello tsnet][docs-hello-tsnet-create-a-tsnet].

Create a new directory for the tshello app:

```shell
mkdir tshello
cd tshello
```

Start the Go module:

```shell
go mod init tshello
go get tailscale.com/tsnet
```

Create a file named tshello.go. This code is from the [Hello tsnet][docs-hello-tsnet-create-a-tsnet] guide. Visit that guide for a detailed explanation of how the code works.

Start with the package declaration and import statements. The imports include standard Go libraries for networking, HTTP operations, and TLS, along with the Tailscale tsnet package.

```go
// This program demonstrates how to use tsnet as a library.
package main

import (
    "crypto/tls"
    "flag"
    "fmt"
    "html"
    "log"
    "net/http"
    "strings"

    "tailscale.com/tsnet"
)
```

Define a command-line flag for the server address. This lets you specify which port the server listens on, defaulting to port 80.

```go
var (
   addr = flag.String("addr", ":80", "address to listen on")
)
```

The main function parses command-line flags and initializes the tsnet server. The server creates a TCP listener and obtains a local client for interacting with the Tailscale network.

```go
func main() {
    flag.Parse()
    srv := new(tsnet.Server)
    defer srv.Close()
    ln, err := srv.Listen("tcp", *addr)
    if err != nil {
       log.Fatal(err)
    }
    defer ln.Close()

    lc, err := srv.LocalClient()
    if err != nil {
     log.Fatal(err)
    }
```

When the server listens on port 443, wrap the listener with TLS using Tailscale's automatic certificate provisioning. This provides HTTPS without manual certificate management.

## Step 4: Create a basic tsnet app (cont. 1)

```go
    if *addr == ":443" {
       ln = tls.NewListener(ln, &tls.Config{
          GetCertificate: lc.GetCertificate,
     })
    }
```

The HTTP handler uses the WhoIs API to identify connecting clients through Tailscale's authentication. This demonstrates how the app can verify user identity without implementing separate authentication logic.

```go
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
}
```

Add a helper function that extracts the first label from a domain name. This utility function helps format the device name in the HTTP response.

```go
func firstLabel(s string) string {
    s, _, _ = strings.Cut(s, ".")
    return s
}
```

This application creates a tsnet server that joins your tailnet with the hostname "tshello". The HTTP handler identifies connecting users through [Tailscale's WhoIs API][xt-tailscale-go-whois], demonstrating that the app can authenticate connections through your tailnet's identity layer.

Install the required dependencies:

```shell
go mod tidy
```

The go mod tidy command downloads the tsnet library and its dependencies. Your go.mod file now includes the exact versions of all required packages.

Test the app locally to make sure it compiles and runs:

```shell
go build -o tshello
./tshello -addr tshello
```

The app starts and attempts to join your tailnet. If you're not already authenticated with Tailscale on your local device, it prompts you to authenticate. Follow the instructions to authenticate.
