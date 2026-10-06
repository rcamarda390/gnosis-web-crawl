---
title: "Raising a Pull Request"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/raising-a-pr.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Raising a Pull Request."
relates_to: ["bifrost-contributing-raising-a-pr-2"]
---

# Raising a Pull Request

> Source: https://docs.getbifrost.ai/contributing/raising-a-pr.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Raising a Pull Request.

> Guidelines for submitting high-quality pull requests to Bifrost.

## Before You Start

1. **Create an issue first** (if one doesn't exist) - Discuss the change with the maintainers
2. **Fork the repository** and create a feature branch from `dev` (the default development branch; `main` is reserved for releases). Target `dev` when opening your PR.
3. **Set up your development environment** using [these instructions](/contributing/setting-up-repo)
4. **Run tests locally** to ensure everything works

## Commit Message Format

All commits should follow a standardized format. **For each package/directory you modify, include a separate commit message line** describing the change in that package.

## Format

```
[type]: description

Additional details if needed (optional)
```

## Types

* **feat** - New feature
* **fix** - Bug fix
* **refactor** - Code refactoring (no feature change, no bug fix)
* **docs** - Documentation changes
* **test** - Test changes
* **chore** - Build, dependencies, tooling changes
* **perf** - Performance improvements

## Examples

**Single Package Change:**

```
[fix]: handle connection timeout in MCP client manager
```

**Multiple Packages:**
If your change affects multiple packages, include the package name or affected module in the description:

```
[fix]: MCP client - add retry logic to connection establishment

This fixes intermittent connection failures by implementing exponential backoff.
Affected packages:
- core/mcp/clientmanager.go
- core/mcp/healthmonitor.go
```

**Provider-Specific Changes:**

```
[fix]: OpenAI provider - handle streaming response errors
[feat]: Anthropic provider - add support for batch API
```

**Multiple Commits for Multiple Packages:**
If you're making significant changes to multiple packages, consider separate commits:

```bash theme={null}
git commit -m "[feat]: Add retry mechanism to MCP core utilities"
git commit -m "[fix]: Update OpenAI integration with retry support"
git commit -m "[docs]: Document MCP resilience strategy"
```

## All Packages Modified Should Be Listed

When creating a commit, always mention which packages/components are affected:

```
[feat]: Add semantic caching plugin

Changes:
- plugins/semanticcache/ - Core caching logic
- core/bifrost.go - Plugin registration
- transports/bifrost-http/server.go - Cache middleware integration

Benefits:
- Reduces API costs by 30-40%
- Improves response latency for similar queries
```

<Tip>
  Use a structured format that makes it easy to understand at a glance what changed and where.
</Tip>

## Maintaining Changelogs

For each package you modify, update the corresponding `changelog.md` file with your changes. Changelog entries are used to generate release notes and communicate changes to users.

## Changelog File Locations

Each package that receives updates should have a `changelog.md` file:

* `core/changelog.md` - Core package changes
* `framework/changelog.md` - Framework changes
* `transports/changelog.md` - Transport layer changes
* `plugins/{plugin-name}/changelog.md` - Specific plugin changes

## Changelog Entry Format

Each changelog entry follows this exact format:

```
[type]: description [@Your Name](https://github.com/yourname)
```

**Required Components:**

* **Type**: One of `feat`, `fix`, `refactor`, `docs`, `test`, `chore`, or `perf`
* **Description**: Clear, concise description (under 100 characters)
* **Author**: Your GitHub profile link (recommended)

## Change Types Reference

| Type | Usage | Example |
| - | - | - |
| **feat** | New feature | `[feat]: add exponential backoff retry mechanism` |
| **fix** | Bug fix | `[fix]: handle connection timeout in MCP client` |
| **refactor** | Code refactoring (no behavior change) | `[refactor]: simplify model caching` |
| **docs** | Documentation updates | `[docs]: clarify semantic caching behavior` |
| **test** | Test additions/modifications | `[test]: add regression tests for retry logic` |
| **chore** | Build, dependencies, tooling | `[chore]: upgrade dependencies to latest versions` |
| **perf** | Performance improvements | `[perf]: optimize model lookup to O(1)` |
