---
title: "Jira Search & Fields: Jira Search & Fields (continued 2)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-search-fields.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Jira Search & Fields: Jira Search & Fields (continued 2)."
relates_to: ["atlassian-mcp-docs-tools-jira-search-fields"]
---

# Jira Search & Fields

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-search-fields.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Jira Search & Fields: Jira Search & Fields (continued 2).

## Jira Search & Fields (continued 2)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `field_id` | `string` | Yes | Custom field ID (e.g., 'customfield\_10001'). Use jira\_search\_fields to find field IDs. |
| `context_id` | `string` | No | Field context ID (Cloud only). If omitted, auto-resolves to the global context. |
| `project_key` | `string` | No | Project key (required for Server/DC). Example: 'PROJ' |
| `issue_type` | `string` | No | Issue type name (required for Server/DC). Example: 'Bug' |
| `contains` | `string` | No | Case-insensitive substring filter on option values. Also matches child values in cascading selects. |
| `return_limit` | `integer` | No | Maximum number of results to return (applied after filtering). |
| `values_only` | `boolean` | No | If true, return only value strings in a compact JSON format instead of full option objects. |
| **Example:** | | | |

```json theme={null}
{"field_id": "customfield_10001", "contains": "high", "return_limit": 5, "values_only": true}
```

<Tip>
  Use `contains` to filter large option lists (e.g., hundreds of values). Combine with `values_only: true` for a compact response.
</Tip>

***

### Get Project Issue Types

Get available issue types for a Jira project.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `project_key` | `string` | Yes | Jira project key (e.g., 'PROJ', 'JTEST') |
| **Example:** | | | |

```json theme={null}
{"project_key": "PROJ"}
```

<Note>
  The response includes each type's ID, name, description, subtask flag, and untranslated name when Jira provides one.
</Note>

***

### Get Create Fields

Get fields available for creating an issue of a specific type.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `project_key` | `string` | Yes | Jira project key (e.g., 'PROJ', 'JTEST') |
| `issue_type_id` | `string` | Yes | The issue type ID (from get\_project\_issue\_types). Example: '10002' for Task. |
| **Example:** | | | |

## Jira Search & Fields (continued 3)

```json theme={null}
{"project_key": "PROJ", "issue_type_id": "10002"}
```

<Tip>
  Use `jira_get_field_options` to retrieve allowed values for a custom field.
</Tip>

<Note>
  Each field includes its field ID, name, required flag, and schema.
</Note>

***

### Get Project Fields

Get the fields available on issues of a project (the create schema),

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `project_key` | `string` | Yes | The project key, e.g. 'PROJ'. |

***

### Search Projects

Search for Jira projects by name or key prefix.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `query` | `string` | Yes | Name or key prefix to search for |
| `max_results` | `integer` | No | Maximum number of results to return |
| `current_project_ids` | `string` | No | Comma-separated list of project IDs to exclude from results |

***

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
