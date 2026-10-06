---
title: "Configuration: Toolset Filtering"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/configuration.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Configuration: Toolset Filtering."
relates_to: ["atlassian-mcp-docs-configuration", "atlassian-mcp-docs-configuration-4"]
---

# Configuration

> Source: https://mcp-atlassian.soomiles.com/docs/configuration.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Configuration: Toolset Filtering.

## Toolset Filtering

Toolsets provide group-level tool control. Instead of listing individual tool names,
enable entire groups of related tools at once using the `TOOLSETS` environment variable.

```bash theme={null}
# Restrict to core tools only (~35 tools across 6 core toolsets)
TOOLSETS=default

# Core tools plus agile boards/sprints
TOOLSETS=default,jira_agile

# Deprecated tools only, for migration compatibility
TOOLSETS=legacy

# Core tools plus deprecated tools during migration
TOOLSETS=default,legacy

# All toolsets (same as current default when TOOLSETS is unset)
TOOLSETS=all
```

Command-line alternative:

```bash theme={null}
uvx mcp-atlassian --toolsets "default,jira_agile"
```

**Core toolsets** (included with `TOOLSETS=default`):
`jira_issues`, `jira_fields`, `jira_comments`, `jira_transitions`, `confluence_pages`, `confluence_comments`

The opt-in **`legacy` toolset** contains deprecated tools retained while users
migrate to their replacement tools. Use `TOOLSETS=legacy` to expose only those
tools, or combine it with another selection such as `TOOLSETS=default,legacy`.
It is not included in `TOOLSETS=default`.

When both `TOOLSETS` and `ENABLED_TOOLS` are set, they intersect — a tool must pass
both filters. If `TOOLSETS` is not set, all toolsets are currently enabled.

<Warning>
  In v0.22.0, the default will change from all toolsets to 6 core toolsets only.
  Set `TOOLSETS=all` explicitly to preserve current behavior.
</Warning>

<Note>
  Unknown toolset names are silently ignored. If **all** names are unknown, no tools are
  enabled (fail-closed behavior to prevent accidental exposure).
</Note>

See [Toolset Groups](/docs/tools-reference#toolset-groups) for the full list of available toolsets.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
