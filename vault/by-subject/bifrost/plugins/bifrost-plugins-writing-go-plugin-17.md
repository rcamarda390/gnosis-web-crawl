---
title: "Writing Go Plugins: Do I need to rebuild my plugin when upgrading Bifrost?"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Do I need to rebuild my plugin when upgrading Bifrost?."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-16", "bifrost-plugins-writing-go-plugin-18"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Do I need to rebuild my plugin when upgrading Bifrost?.

## Do I need to rebuild my plugin when upgrading Bifrost?

**Yes, absolutely.** Plugins must be compiled against the exact same version of `github.com/maximhq/bifrost/core` that Bifrost is using. This is a fundamental requirement of Go's plugin system.

When you upgrade Bifrost, you must:

1. Update your plugin's `go.mod` to use the matching core version
2. Rebuild the plugin with the same Go version
3. Redeploy the plugin alongside the new Bifrost version

**Example:**

If upgrading from Bifrost v1.2.17 to v1.3.0:

```bash theme={null}
# Update your plugin dependency
go get github.com/maximhq/bifrost/core@v1.3.0
go mod tidy

# Rebuild the plugin
go build -buildmode=plugin -o my-plugin.so main.go
```

<Warning>
  **Version mismatch will cause runtime errors!** If your plugin is compiled with v1.2.17 but Bifrost is running v1.3.0, the plugin will fail to load with cryptic errors about package versions.
</Warning>

## Should plugin builds be part of my deployment pipeline?

**Yes, strongly recommended.** Your plugin build and deployment should be tightly coupled with your Bifrost deployment.

**Recommended CI/CD Workflow:**

```yaml theme={null}
# Example GitHub Actions workflow
name: Deploy Bifrost with Plugins

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      # 1. Checkout code
      - uses: actions/checkout@v3

      # 2. Setup Go
      - uses: actions/setup-go@v4
        with:
          go-version: '1.26.1'

      # 3. Build Bifrost
      - name: Build Bifrost
        run: |
          cd transports/bifrost-http
          go build -o bifrost-http

      # 4. Build ALL plugins with matching version
      - name: Build Plugins
        run: |
          cd plugins/my-plugin
          # Ensure plugin uses same core version as Bifrost
          go get github.com/maximhq/bifrost/core@${{ env.BIFROST_VERSION }}
          go mod tidy
          go build -buildmode=plugin -o my-plugin.so main.go

      # 5. Bundle everything together
      - name: Create deployment bundle
        run: |
          mkdir -p deploy/plugins
          cp transports/bifrost-http/bifrost-http deploy/
          cp plugins/my-plugin/my-plugin.so deploy/plugins/
          cp config.json deploy/

      # 6. Deploy bundle to your infrastructure
      - name: Deploy to Production
        run: |
          # Upload to S3, copy to servers, deploy to K8s, etc.
          ./deploy.sh
```

**Key Principles:**

1. **Version Lock** - Pin your plugin dependencies to specific Bifrost versions
2. **Atomic Deployment** - Deploy Bifrost and plugins together as a single unit
3. **Build Verification** - Test plugin loading as part of CI
4. **Rollback Strategy** - Keep previous plugin versions for rollbacks

## How do I handle plugin versioning in production?

Organize your plugin deployments by version:

```
/opt/bifrost/
├── v1.3.0/
│   ├── bifrost-http
│   └── plugins/
│       ├── my-plugin.so
│       └── cache-plugin.so
├── v1.2.17/
│   ├── bifrost-http
│   └── plugins/
│       ├── my-plugin.so
│       └── cache-plugin.so
└── current -> v1.3.0/  # Symlink to active version
```

This allows easy rollbacks:

```bash theme={null}
# Rollback to previous version
ln -sfn /opt/bifrost/v1.2.17 /opt/bifrost/current
systemctl restart bifrost
```

## Can I use different plugin versions for different Bifrost instances?

**No.** Each plugin must match the exact core version of the Bifrost instance loading it. If you're running multiple Bifrost versions (e.g., staging vs production), you need separate plugin builds for each version.

```
staging/
  bifrost-http (v1.3.0)
  plugins/
    my-plugin-v1.3.0.so

production/
  bifrost-http (v1.2.17)
  plugins/
    my-plugin-v1.2.17.so
```

## What happens if I forget to rebuild a plugin?

You'll see errors like:

```
plugin: symbol Init not found in plugin github.com/you/plugin
plugin was built with a different version of package github.com/maximhq/bifrost/core
```

**Solution:** Rebuild the plugin with the correct core version. See the [Version Mismatch Errors](#version-mismatch-errors) troubleshooting section for detailed diagnosis steps using `go version -m`.
