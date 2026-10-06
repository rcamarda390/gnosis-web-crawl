---
title: "Jira Links & Versions: Jira Links & Versions (continued 2)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-links-versions.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Jira Links & Versions: Jira Links & Versions (continued 2)."
relates_to: ["atlassian-mcp-docs-tools-jira-links-versions"]
---

# Jira Links & Versions

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-links-versions.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Jira Links & Versions: Jira Links & Versions (continued 2).

## Jira Links & Versions (continued 2)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `project_key` | `string` | Yes | Jira project key (e.g., 'PROJ', 'ACV2') |
| `name` | `string` | Yes | Name of the version |
| `start_date` | `string` | No | Start date (YYYY-MM-DD) |
| `release_date` | `string` | No | Release date (YYYY-MM-DD) |
| `description` | `string` | No | Description of the version |

***

### Batch Create Versions

Batch create multiple versions in a Jira project.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `project_key` | `string` | Yes | Jira project key (e.g., 'PROJ', 'ACV2') |
| `versions` | `string` | Yes | JSON array of version objects. Each object should contain: - name (required): Name of the version - startDate (optional): Start date (YYYY-MM-DD) - releaseDate (optional): Release date (YYYY-MM-DD) - description (optional): Description of the version Example: \[ `{"name": "v1.0", "startDate": "2025-01-01", "releaseDate": "2025-02-01", "description": "First release"}`, `{"name": "v2.0"}` ] |

***

### Update Version

Update an existing fix version in a Jira project.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `version_id` | `string` | Yes | Numeric ID of the version to update (e.g. '10001') |
| `name` | `string` | No | New name for the version |
| `description` | `string` | No | New description for the version |
| `start_date` | `string` | No | New start date (YYYY-MM-DD) |
| `release_date` | `string` | No | New release date (YYYY-MM-DD) |
| `archived` | `boolean` | No | Set archived flag (true to archive) |
| `released` | `boolean` | No | Set released flag (true to mark released) |

***

### Get Project Epic Hierarchy

Group a project's epics under their cross-project parent issues.

**Parameters:**

## Jira Links & Versions (continued 3)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `project_key` | `string` | Yes | Jira project key (e.g., 'PROJ') |
| `max_epics` | `integer` | No | Maximum number of epics to fetch (1-500) |

***

### Get Cross-Project Dependencies

Find all cross-project issue links for a project.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `project_key` | `string` | Yes | Jira project key (e.g., 'PROJ') |
| `max_issues` | `integer` | No | Maximum issues to scan for links (1-500) |

***

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
