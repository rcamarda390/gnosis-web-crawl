---
title: "Tools Reference: Toolset Groups (cont. 3)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools-reference.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Tools Reference: Toolset Groups (cont. 3)."
relates_to: ["atlassian-mcp-docs-tools-reference", "atlassian-mcp-docs-tools-reference-2"]
---

# Tools Reference

> Source: https://mcp-atlassian.soomiles.com/docs/tools-reference.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Tools Reference: Toolset Groups (cont. 3).

## Toolset Groups (cont. 3)

```bash theme={null}
# All toolsets are enabled when TOOLSETS is not set.
# To restrict to core toolsets plus specific extras:
TOOLSETS=default,jira_agile,jira_attachments

# Enable deprecated tools only while migrating to their replacements:
TOOLSETS=legacy

# Enable all toolsets (98 tools)
TOOLSETS=all

# Command line
uvx mcp-atlassian --toolsets "default,jira_agile"
```

## Enable Specific Tools

Use `ENABLED_TOOLS` environment variable or `--enabled-tools` flag:

```bash theme={null}
# Environment variable
ENABLED_TOOLS="confluence_search,jira_get_issue,jira_search"

# Command line
uvx mcp-atlassian --enabled-tools "confluence_search,jira_get_issue,jira_search"
```

## Read-Only Mode

Disable all write operations:

```bash theme={null}
READ_ONLY_MODE=true
```

When enabled, only read operations are available regardless of `ENABLED_TOOLS` setting.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
