---
title: "Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 4: Create a basic tsnet app (cont"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 4: Create a basic tsnet app (cont."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-6.md
---

# Connect GitHub CI/CD workflows to private infrastructure without public exposure

> Source: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 4: Create a basic tsnet app (cont.

## Step 4: Create a basic tsnet app (cont. 2)

After you connect, the app displays its [Tailscale IP address][docs-100.x-addresses]. You can access it from any device in your tailnet using the hostname you specified or the tailnet IP address.

Stop the local test with CTRL+C. Your demonstration app is ready for automated testing in GitHub Actions.

Before continuing, initialize Git and link the local repository to your GitHub repository:

```shell
git init
git remote add origin https://github.com/<username>/<repository-name>.git
git commit -m "Init tshello app"
git push -u origin main
```

You manually verified the program, but now you'll create a test that ensures it works. You'll eventually run this test within your GitHub action.

You have a basic tsnet app that joins your tailnet. Next, you'll create a Go test that verifies the app can communicate over Tailscale.

> Tip:
>
> You can access the complete code for the guide in the [tailscale-dev/secure-github-runners][xt-gh-secure-github-runners] repository on GitHub.

## Step 5: Create a Go test

Next, you'll add a [Go test][xt-go-tests] file with tests that verify your GitHub Actions runner can successfully communicate over the Tailscale network. These tests ensure the tshello app functions correctly and can identify connecting clients through Tailscale's authentication.

> Warning:
>
> For this test to work, you need to have created an [auth key][docs-auth-keys] and used it to define the TS_AUTHKEY environment variable locally and in the GitHub repository secrets. If you skipped creating an auth key, the test will still run, but it will skip the Tailscale connectivity test.

Create a .env file and add the following to it (replacing the placeholder with your auth key):

```
TS_AUTHKEY=<your-ts-auth-key>
```

Create a Go test file named tshello_test.go. The test file includes integration tests that verify Tailscale network connectivity and unit tests that validate code behavior without network access. The integration tests verify server initialization, HTTP client connectivity over the tailnet, and DNS resolution across peers.

Start by declaring the package and importing the necessary dependencies. The imports include standard Go libraries for testing, networking, and HTTP operations, along with the Tailscale tsnet package for creating ephemeral Tailscale nodes.

```go
package main

import (
 "context"
 "fmt"
 "io"
 "net"
 "net/http"
 "os"
 "strings"
 "testing"
 "time"

 "tailscale.com/tsnet"
)
```

The tsnet package provides the core functionality for creating temporary Tailscale devices (ephemeral nodes) that join your tailnet during test execution. The standard library packages handle HTTP operations, context management, and network operations.

The first test function verifies the tshello server can initialize correctly, create a listener, and shut down gracefully. This test creates a temporary tsnet server, starts an HTTP server, and validates the startup process.
