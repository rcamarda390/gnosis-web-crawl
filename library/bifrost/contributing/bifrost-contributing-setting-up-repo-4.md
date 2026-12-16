---
title: "Setting up the repository: Troubleshooting"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/setting-up-repo.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setting up the repository: Troubleshooting."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-setting-up-repo.md
  - by-subject/bifrost/contributing/bifrost-contributing-setting-up-repo-3.md
---

# Setting up the repository

> Source: https://docs.getbifrost.ai/contributing/setting-up-repo.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setting up the repository: Troubleshooting.

## Troubleshooting

### Common Issues

Go workspace issues:

```bash theme={null}
# Reset the workspace
make work-clean
make setup-workspace
```

UI dependency issues:

```bash theme={null}
# Clean and reinstall UI dependencies
rm -rf ui/node_modules
make install-ui
```

Port conflicts:

```bash theme={null}
# Use different ports
PORT=9090 make dev
```

If a process is running on a port you need to use, you may need to terminate or kill it first:

```bash theme={null}
# Kill the process on port 8080
kill -9 $(lsof -t -i:8080)
```

Hot reload not working:

```bash theme={null}
# Ensure Air is installed
which air || go install github.com/air-verse/air@latest

# Check if .air.toml exists in transports/bifrost-http/
ls transports/bifrost-http/.air.toml

# Alternatively, use Pulse instead of Air
make dev-pulse
```

### Getting Help

* Check logs: Development logs appear in your terminal
* Verify prerequisites: Ensure Go, Node.js, and make are properly installed
* Clean build: Run make clean and try again
* Discord: Join our [Discord community](https://discord.gg/exN5KAydbU) for real-time help

## Next Steps

Once your development environment is running:

1. Explore the UI: Visit [http://localhost:8080](http://localhost:8080) to see the web interface
2. Make API calls: Test the API endpoints at [http://localhost:8080/v1/](http://localhost:8080/v1/)
3. Understand the architecture: Read our [request flow documentation](by-subject/bifrost/architecture/bifrost-architecture-core-request-flow.md) to understand how Bifrost works internally
4. Read the documentation: Check out our [complete documentation](by-subject/bifrost/general/bifrost-index.md)
5. Review contribution guidelines: See our [code conventions](by-subject/bifrost/contributing/bifrost-contributing-code-conventions.md) and [PR guidelines](by-subject/bifrost/contributing/bifrost-contributing-raising-a-pr.md)

## Quick Reference

```bash theme={null}
# Essential commands for daily development
make dev          # Start development environment
make test-all     # Run all tests
make fmt          # Format code
make clean        # Clean build artifacts
make help         # Show all available commands
```

Happy coding! 🚀
