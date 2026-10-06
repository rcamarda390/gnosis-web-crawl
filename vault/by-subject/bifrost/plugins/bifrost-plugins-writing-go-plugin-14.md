---
title: "Writing Go Plugins: Step 3: Create a Makefile"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Step 3: Create a Makefile."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-13", "bifrost-plugins-writing-go-plugin-15"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Step 3: Create a Makefile.

## Step 3: Create a Makefile

Create a `Makefile` to automate building your plugin:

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

This creates `build/my-plugin.so` in your project directory.

For production, you may need to build for specific platforms:

```bash theme={null}
# Build for Linux AMD64
GOOS=linux GOARCH=amd64 go build -buildmode=plugin -o my-plugin-linux-amd64.so main.go

# Build for Linux ARM64
GOOS=linux GOARCH=arm64 go build -buildmode=plugin -o my-plugin-linux-arm64.so main.go

# Build for macOS ARM64 (M1/M2)
GOOS=darwin GOARCH=arm64 go build -buildmode=plugin -o my-plugin-darwin-arm64.so main.go
```

<Warning>
  **Cross-compilation doesn't work for plugins!** You must build on the target platform. If you need a Linux plugin, build it on a Linux machine or use Docker.
</Warning>

## Step 5: Configure Bifrost to Load Your Plugin

Add your plugin to Bifrost's `config.json`:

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

* `enabled` - Set to `true` to load the plugin
* `name` - Plugin identifier (used in logs)
* `path` - Absolute or relative path to the `.so` file
* `config` - Plugin-specific configuration passed to `Init()`

## Step 6: Test Your Plugin

Start Bifrost and verify your plugin loads:

```bash theme={null}
./bifrost-http
```

You should see output like:

```
Init called
[INFO] Plugin loaded: Hello World Plugin
```

Make a test request:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

Check the logs for plugin hook calls:

<Tabs>
  <Tab title="v1.5.x+ (non-streaming)">
    ```
    HTTPTransportPreHook called
    PreLLMHook called
    PostLLMHook called
    HTTPTransportPostHook called
    ```
  </Tab>

  <Tab title="v1.5.x+ (streaming)">
    ```
    HTTPTransportPreHook called
    PreLLMHook called
    PostLLMHook called
    HTTPTransportStreamChunkHook called (per chunk)
    ```
  </Tab>

  <Tab title="v1.4.x (non-streaming)">
    ```
    HTTPTransportPreHook called
    PreLLMHook called
    PostLLMHook called
    HTTPTransportPostHook called
    ```
  </Tab>

  <Tab title="v1.4.x (streaming)">
    ```
    HTTPTransportPreHook called
    PreLLMHook called
    PostLLMHook called
    HTTPTransportStreamChunkHook called (per chunk)
    ```
  </Tab>

  <Tab title="v1.3.x">
    ```
    TransportInterceptor called
    PreHook called
    PostHook called
    ```
  </Tab>
</Tabs>
