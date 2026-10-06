---
title: "Common Workflows: Cross-Product Workflows"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/guides/common-workflows.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Common Workflows: Cross-Product Workflows."
relates_to: ["atlassian-mcp-docs-guides-common-workflows"]
---

# Common Workflows

> Source: https://mcp-atlassian.soomiles.com/docs/guides/common-workflows.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Common Workflows: Cross-Product Workflows.

## Cross-Product Workflows

### Link Jira Issues to Confluence Pages

1. **Create a Confluence page with project context:**

```json theme={null}
confluence_create_page: {"space_key": "DEV", "title": "Sprint 42 Retrospective", "content": "## Sprint 42\n\nSee PROJ-100 through PROJ-120 for completed work."}
```

2. **Add a remote link from Jira to Confluence:**

```json theme={null}
jira_create_remote_issue_link: {"issue_key": "PROJ-100", "url": "https://your-instance.atlassian.net/wiki/spaces/DEV/pages/12345678", "title": "Sprint 42 Retro"}
```

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
