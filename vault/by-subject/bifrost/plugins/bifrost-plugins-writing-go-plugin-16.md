---
title: "Writing Go Plugins: Version Mismatch Errors"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Version Mismatch Errors."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-15", "bifrost-plugins-writing-go-plugin-17"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Version Mismatch Errors.

## Version Mismatch Errors

**Error**: `plugin was built with a different version of package`

**Why this happens**: Go's plugin system requires **exact version matching** for:

* The Go compiler version
* **All shared packages** (especially `github.com/maximhq/bifrost/core`)
* **Transitive dependencies** (packages that your dependencies depend on)

This is more strict than typical Go builds. Even if only one transitive dependency differs by a patch version, the plugin will fail to load.

**Solution**: Ensure your plugin is built with the exact same versions as Bifrost.

**Step 1: Diagnose the mismatch**

Use `go version -m` to inspect the build info of both your plugin and the Bifrost binary:

```bash theme={null}
# Check what versions your plugin was built with:
$ go version -m my-plugin.so
my-plugin.so: go1.27.0
  dep  github.com/maximhq/bifrost/core  v1.3.50
  dep  github.com/valyala/fasthttp      v1.51.0

# Check what versions Bifrost was built with:
$ go version -m bifrost-http
bifrost-http: go1.27.0
  dep  github.com/maximhq/bifrost/core  v1.3.54   # <-- MISMATCH!
  dep  github.com/valyala/fasthttp      v1.55.0   # <-- MISMATCH!
```

Notice that even though the Go version matches (`go1.27.0`), the **package versions** are different - this causes the error.

**Step 2: Update your plugin dependencies**

```bash theme={null}
# Update to match Bifrost's core version
go get github.com/maximhq/bifrost/core@v1.3.54
go mod tidy

# Rebuild the plugin
go build -buildmode=plugin -o my-plugin.so main.go
```

**Step 3: Verify the fix**

```bash theme={null}
# Confirm versions now match
$ go version -m my-plugin.so | grep bifrost
  dep  github.com/maximhq/bifrost/core  v1.3.54  # Now matches!
```

<Tip>
  **Pro tip**: Pin exact versions in your `go.mod` and keep your plugin's dependencies in sync with the Bifrost version you're deploying. Consider building both Bifrost and your plugins in the same CI pipeline to guarantee version alignment.
</Tip>

## Platform/Architecture Mismatch

**Error**: `cannot load plugin built for GOOS=linux on darwin`

**Solution**: Build on the target platform or use the correct GOOS/GOARCH for your system.

## Function Not Found

**Error**: `plugin: symbol Init not found`

**Solution**: Ensure all required functions are exported (start with capital letter) and have the correct signature. The loader treats every hook as optional except `GetName` and `Cleanup` — including the MCP hook quartet (`PreMCPHook`, `PostMCPHook`, `PreMCPConnectionHook`, `PostMCPConnectionHook`). A typo in a hook name silently disables that hook rather than failing the load.

## Source Code Reference

The complete hello-world example is available in the Bifrost repository:

* **Full Example**: [examples/plugins/hello-world](https://github.com/maximhq/bifrost/tree/main/examples/plugins/hello-world)
* **main.go**: [Plugin implementation](https://github.com/maximhq/bifrost/blob/main/examples/plugins/hello-world/main.go)
* **Makefile**: [Build configuration](https://github.com/maximhq/bifrost/blob/main/examples/plugins/hello-world/Makefile)
* **go.mod**: [Dependencies](https://github.com/maximhq/bifrost/blob/main/examples/plugins/hello-world/go.mod)

## Real-World Plugin Examples

Explore production-ready plugins in the Bifrost repository:

* **[Mocker Plugin](https://github.com/maximhq/bifrost/tree/main/plugins/mocker)** - Mock responses for testing
* **[Logging Plugin](https://github.com/maximhq/bifrost/tree/main/plugins/logging)** - Advanced request/response logging
* **[Semantic Cache Plugin](https://github.com/maximhq/bifrost/tree/main/plugins/semanticcache)** - Cache based on semantic similarity
* **[Governance Plugin](https://github.com/maximhq/bifrost/tree/main/plugins/governance)** - Rate limiting and budget controls
* **[JSON Parser Plugin](https://github.com/maximhq/bifrost/tree/main/plugins/jsonparser)** - Parse and validate JSON responses
