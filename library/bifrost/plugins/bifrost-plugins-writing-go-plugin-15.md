---
title: "Writing Go Plugins: Understanding Each Function (cont. 18)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Understanding Each Function (cont. 18)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-14.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-16.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Understanding Each Function (cont. 18).

## Understanding Each Function (cont. 18)

> [!NOTE]
>
> BifrostContextKeyUserEmail is only populated on Enterprise deployments with [user provisioning (OIDC + SCIM)](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md) enabled; elsewhere it is always empty, making this exact plugin a no-op. Treat the email header as just one example of the pattern: any header can be injected this way. The inbound request headers are also available on the context under BifrostContextKeyRequestHeaders (a map[string]string with lowercased keys), so a value the caller sent can be transformed and re-injected too.

Key points:

* The per-client allowlist still applies. At execution time every header in BifrostContextKeyMCPExtraHeaders (plugin-injected or caller-forwarded) is checked against the MCP client's allowed_extra_headers. Add X-User-Email (or "*") to each client that should receive it, otherwise the header is silently dropped on the wire. Note the allowlist is delivery gating, not privacy scoping: a client configured with "*" accepts every injected header, so restrict sensitive headers to their intended destination in the hook itself (the req.ClientName guard above).
* HTTP and SSE only. STDIO and in-process transports carry no HTTP headers, so the injection is a no-op for them.
* The Connect hooks are the wrong place for this: Connect runs once per shared transport, before any per-request identity exists, so there is no single caller to stamp. Per-request identity belongs in the envelope hooks.
* The other MCP hook symbols don't need to be exported for this plugin to load; the loader treats each hook as optional.

#### Cleanup() error

Called on Bifrost shutdown. Use this to:

* Close database connections
* Flush buffers
* Save state
* Release resources

## Step 3: Create a Makefile

Create a Makefile to automate building your plugin:

```makefile theme={null}
.PHONY: all build clean install help

PLUGIN_NAME = my-plugin
OUTPUT_DIR = build

# Platform detection
UNAME_S := $(shell uname -s)
ifeq ($(UNAME_S),Linux)
	PLUGIN_EXT = .so
	PLATFORM = linux
endif
ifeq ($(UNAME_S),Darwin)
	PLUGIN_EXT = .so
	PLATFORM = darwin
endif

# Architecture detection
UNAME_M := $(shell uname -m)
ifeq ($(UNAME_M),x86_64)
	ARCH = amd64
endif
ifeq ($(UNAME_M),arm64)
	ARCH = arm64
endif

OUTPUT = $(OUTPUT_DIR)/$(PLUGIN_NAME)$(PLUGIN_EXT)

build: ## Build the plugin for current platform
	@echo "Building plugin for $(PLATFORM)/$(ARCH)..."
	@mkdir -p $(OUTPUT_DIR)
	go build -buildmode=plugin -o $(OUTPUT) main.go
	@echo "Plugin built successfully: $(OUTPUT)"

clean: ## Remove build artifacts
	@rm -rf $(OUTPUT_DIR)

install: build ## Build and install to Bifrost plugins directory
	@mkdir -p ~/.bifrost/plugins
	@cp $(OUTPUT) ~/.bifrost/plugins/
	@echo "Plugin installed to ~/.bifrost/plugins/"
```

## Step 4: Build Your Plugin

Build the plugin using the Makefile:

```bash theme={null}
make build
```

This creates build/my-plugin.so in your project directory.

For production, you may need to build for specific platforms:

```bash theme={null}
# Build for Linux AMD64
GOOS=linux GOARCH=amd64 go build -buildmode=plugin -o my-plugin-linux-amd64.so main.go

# Build for Linux ARM64
GOOS=linux GOARCH=arm64 go build -buildmode=plugin -o my-plugin-linux-arm64.so main.go

# Build for macOS ARM64 (M1/M2)
GOOS=darwin GOARCH=arm64 go build -buildmode=plugin -o my-plugin-darwin-arm64.so main.go
```

> [!WARNING]
>
> Cross-compilation doesn't work for plugins! You must build on the target platform. If you need a Linux plugin, build it on a Linux machine or use Docker.

## Step 5: Configure Bifrost to Load Your Plugin

Add your plugin to Bifrost's config.json:

```json theme={null}
{
  "plugins": [
    {
      "enabled": true,
      "name": "my-plugin",
      "path": "/path/to/my-plugin.so",
      "config": {
        "api_key": "your-api-key",
        "custom_setting": "value"
      }
    }
  ]
}
```

### Plugin Configuration Options

* enabled - Set to true to load the plugin
* name - Plugin identifier (used in logs)
* path - Absolute or relative path to the .so file
* config - Plugin-specific configuration passed to Init()
