---
title: "Tools Reference: Enable Specific Tools"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools-reference.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Tools Reference: Enable Specific Tools."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-reference.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-tools-reference-2.md
---

# Tools Reference

> Source: https://mcp-atlassian.soomiles.com/docs/tools-reference.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tools Reference: Enable Specific Tools.

## Enable Specific Tools

Use ENABLED_TOOLS environment variable or --enabled-tools flag:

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

When enabled, only read operations are available regardless of ENABLED_TOOLS setting.
