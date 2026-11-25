---
title: "Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 5: Create a Go test (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 5: Create a Go test (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure-8.md
---

# Connect GitHub CI/CD workflows to private infrastructure without public exposure

> Source: https://tailscale.com/docs/solutions/connect-github-cicd-workflows-to-private-infrastructure-without-public-exposure.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect GitHub CI/CD workflows to private infrastructure without public exposure: Step 5: Create a Go test (cont. 3).

## Step 5: Create a Go test (cont. 3)

Add another test function that verifies DNS lookups work correctly for peers in your tailnet. This test retrieves the list of peers from the Tailscale status and attempts to resolve each peer's hostname.

```go
func TestTshelloDNSResolution(t *testing.T) {
 if testing.Short() {
  t.Skip("skipping test in short mode")
 }

 authKey := os.Getenv("TS_AUTHKEY")
 if authKey == "" {
  t.Skip("TS_AUTHKEY not set, skipping DNS test")
 }

 ctx, cancel := context.WithTimeout(context.Background(), 1*time.Minute)
 defer cancel()

 srv := &tsnet.Server{
  Hostname: "tshello-dns-test",
  Dir:      t.TempDir(),
  AuthKey:  authKey,
 }
 defer srv.Close()

 if err := srv.Start(); err != nil {
  t.Fatalf("failed to start tsnet: %v", err)
 }

 lc, err := srv.LocalClient()
 if err != nil {
  t.Fatalf("failed to get local client: %v", err)
 }

 status, err := lc.Status(ctx)
 if err != nil {
  t.Fatalf("failed to get status: %v", err)
 }

 t.Logf("Current node: %s", status.Self.HostName)
 t.Logf("Tailnet name: %s", status.CurrentTailnet.Name)
 t.Logf("Number of peers: %d", len(status.Peer))

 for _, peer := range status.Peer {
  t.Logf("Peer: %s (%s)", peer.HostName, peer.TailscaleIPs[0])

  ips, err := net.LookupIP(peer.HostName)
  if err != nil {
   t.Logf("Failed to resolve %s: %v", peer.HostName, err)
   continue
  }

  for _, ip := range ips {
   t.Logf("  Resolved IP: %s", ip)
  }
 }
}
```

The test logs information about the current device, the tailnet name, and each device in the tailnet. It attempts DNS resolution for each tailnet device and logs the results, helping you verify that MagicDNS is working correctly in your test environment.

Finally, add a unit test for the firstLabel utility function that extracts the first label from a domain name. This test validates the function works correctly with various input formats.

## Step 5: Create a Go test (cont. 4)

```go
func TestFirstLabel(t *testing.T) {
 tests := []struct {
  input    string
  expected string
 }{
  {"example.com", "example"},
  {"sub.example.com", "sub"},
  {"localhost", "localhost"},
  {"", ""},
  {"single", "single"},
 }

 for _, tt := range tests {
  t.Run(tt.input, func(t *testing.T) {
   result := firstLabel(tt.input)
   if result != tt.expected {
    t.Errorf("firstLabel(%q) = %q, want %q", tt.input, result, tt.expected)
   }
  })
 }
}
```

This table-driven test creates sub tests for each input case and verifies the function produces the expected output. The unit test runs without requiring network access or authentication.

Load the auth key from the .env file:

```shell
export $(cat .env | xargs)
```

Run the tests locally to verify they work:

```shell
go test -v
```

The unit test passes. The integration test doesn't run unless you have a tshello instance running in your tailnet. This behavior is intentional because the integration test will run successfully in your GitHub Actions workflow when the runner joins your tailnet.

Commit and push your changes to your GitHub repository:

```shell
git add .
git commit -m "Add tshello test"
git push -u origin main
```

You now have a unit test and integration test. You're ready to run them on GitHub as part of an action.

> Tip:
>
> You can access the complete code for the guide in the [tailscale-dev/secure-github-runners][xt-gh-secure-github-runners] repository on GitHub.
