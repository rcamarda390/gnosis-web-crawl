---
title: "Writing Go Plugins"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins."
relates_to: ["bifrost-plugins-writing-go-plugin-2"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins.

> Step-by-step guide to creating native Go plugins for Bifrost using shared object (.so) files

## Overview

This guide walks you through creating a native Go plugin for Bifrost using our [hello-world example](https://github.com/maximhq/bifrost/tree/main/examples/plugins/hello-world) as a reference. You'll learn how to structure your plugin, implement required functions, build the shared object, and integrate it with Bifrost.

## Prerequisites

Before you start, ensure you have:

* **Go 1.27.0** installed (must match Bifrost's Go version)
* **Linux or macOS** (Go plugins are not supported on Windows)
* **Bifrost** installed and configured
* Basic understanding of Go programming

<Note>Make sure your go.mod has the go version pinned to 1.26.1</Note>

## Project Structure

A minimal plugin project should have the following structure:

```
hello-world/
├── main.go          # Plugin implementation
├── go.mod           # Go module definition
├── go.sum           # Dependency checksums
├── Makefile         # Build automation
└── .gitignore       # Git ignore patterns
```

## Step 1: Initialize Your Plugin Project

Create a new directory and initialize a Go module:

```bash theme={null}
mkdir my-plugin
cd my-plugin
go mod init github.com/yourusername/my-plugin
```

Add Bifrost as a dependency:

```bash theme={null}
go get github.com/maximhq/bifrost/core@latest
```

Your `go.mod` should look like this:

```go theme={null}
module github.com/yourusername/my-plugin

go 1.27.0

require github.com/maximhq/bifrost/core v1.2.38
```

## Step 2: Implement the Plugin Interface

Create `main.go` with the required plugin functions. Here's the complete hello-world example:
