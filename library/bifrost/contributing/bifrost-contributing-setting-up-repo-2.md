---
title: "Setting up the repository: Manual Setup (Alternative)"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/setting-up-repo.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setting up the repository: Manual Setup (Alternative)."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-setting-up-repo.md
  - by-subject/bifrost/contributing/bifrost-contributing-setting-up-repo-3.md
---

# Setting up the repository

> Source: https://docs.getbifrost.ai/contributing/setting-up-repo.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setting up the repository: Manual Setup (Alternative).

## Manual Setup (Alternative)

If you prefer to set up components manually:

#### 1. Install UI Dependencies

```bash theme={null}
# Install UI dependencies and tools
make install-ui
```

#### 2. Install Air for Hot Reloading

```bash theme={null}
# Install Air if not already installed
make install-air
```

#### 3. Set Up Go Workspace

```bash theme={null}
# Set up Go workspace with all local modules
make setup-workspace
```

This creates a go.work file that links all local modules for development.

#### 4. Build the Application

```bash theme={null}
# Build UI and binary
make build

# Build with local go.work modules (for development)
make build LOCAL=1

# Build with specific version
make build VERSION=1.0.0

# Cross-compile for different platforms
make build GOOS=linux GOARCH=amd64

# Build with dynamic linking (Linux only)
make build DYNAMIC=1
```

#### 5. Run the Application

```bash theme={null}
# Run without hot reload
make run

# Or with hot reload (development)
make dev
```

## Available Make Commands

The Makefile provides numerous commands for development:

## Development Commands

```bash theme={null}
make dev          # Start complete development environment using Air for hot reloading
make dev-pulse    # Start complete development environment using Pulse for hot reloading
make build        # Build UI and bifrost-http binary
make run          # Build and run (no hot reload)
make clean        # Clean build artifacts
```

## Testing Commands

```bash theme={null}
make test         # Run bifrost-http tests
make test-core    # Run all core tests
make test-core PROVIDER=openai  # Run specific provider tests
make test-core PROVIDER=openai TESTCASE=SpeechSynthesisStreamAdvanced/MultipleVoices_Streaming/StreamingVoice_echo  # Run specific test case
make test-core PROVIDER=openai PATTERN=Stream  # Run tests matching a pattern
make test-plugins # Run plugin tests
make test-governance  # Run governance tests
make test-governance TESTCASE=TestVKBudgetExceeded  # Run specific governance test
make test-governance PATTERN=Budget  # Run governance tests matching pattern
make test-all     # Run all tests
make clean-test-reports  # Clean test reports
make generate-html-reports  # Convert XML to HTML reports
```

> [!NOTE]
>
> * For test-core, TESTCASE must use forward-slash separated nested path format (e.g., ParentTest/SubTest/SpecificTest)
> * PATTERN and TESTCASE are mutually exclusive
> * Run make help for every supported variable and additional examples
> * HTML test reports are automatically generated when junit-viewer is available
> * Reports are saved to test-reports/ directory
> * View with: open test-reports/index.html

## Workspace Management

```bash theme={null}
make setup-workspace  # Set up Go workspace for local development
make work-clean       # Remove local go.work files
```

> [!NOTE]
>
> make work-init is deprecated. Use make setup-workspace instead.

## UI Commands

```bash theme={null}
make install-ui   # Install UI dependencies
make build-ui     # Build UI for production
```

## Docker Commands

```bash theme={null}
make docker-image        # Build Docker image (LOCAL=1 uses Dockerfile.local)
make docker-run         # Run Docker container
```

## Documentation

```bash theme={null}
make docs         # Start local documentation server
```

## Code Quality

```bash theme={null}
make lint         # Run linter for Go code
make fmt          # Format Go code
```

## Tool Installation

```bash theme={null}
make install-gotestsum     # Install gotestsum for test reporting
make install-junit-viewer  # Install junit-viewer for HTML reports
```
