---
title: "Jira Forms & Metrics"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/jira-forms-metrics.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Jira Forms & Metrics."
relates_to: []
---

# Jira Forms & Metrics

> Source: https://mcp-atlassian.soomiles.com/docs/tools/jira-forms-metrics.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Jira Forms & Metrics.

> ProForma forms, SLA metrics, dates, and development info

### Get Issue Forms

Get all ProForma forms associated with a Jira issue.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123') |

***

### Get Form Details

Get detailed information about a specific ProForma form.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123') |
| `form_id` | `string` | Yes | ProForma form UUID (e.g., '1946b8b7-8f03-4dc0-ac2d-5fac0d960c6a') |

***

### Update Form Answers

Update form field answers using the Jira Forms REST API.

<Note>This is a **write** tool. Disabled when `READ_ONLY_MODE=true`.</Note>

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123') |
| `form_id` | `string` | Yes | ProForma form UUID (e.g., '1946b8b7-8f03-4dc0-ac2d-5fac0d960c6a') |
| `answers` | `array` | Yes | List of answer objects. Each answer must have: questionId (string), type (TEXT/NUMBER/SELECT/etc), value (any) |

***

### Get Issue Dates

Get date information and status transition history for a Jira issue.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| `include_status_changes` | `boolean` | No | Include status change history with timestamps and durations |
| `include_status_summary` | `boolean` | No | Include aggregated time spent in each status |

***

### Get Issue SLA

Calculate SLA metrics for a Jira issue.

**Parameters:**

## Jira Forms & Metrics (continued 1)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123', 'ACV2-642') |
| `metrics` | `string` | No | Comma-separated list of SLA metrics to calculate. Available: cycle\_time, lead\_time, time\_in\_status, due\_date\_compliance, resolution\_time, first\_response\_time. Defaults to configured metrics or 'cycle\_time,time\_in\_status'. |
| `working_hours_only` | `boolean` | No | Calculate using working hours only (excludes weekends/non-business hours). Defaults to value from JIRA\_SLA\_WORKING\_HOURS\_ONLY environment variable. |
| `include_raw_dates` | `boolean` | No | Include raw date values in the response |
| **Example:** | | | |

```json theme={null}
{"issue_key": "SD-456", "metrics": "cycle_time,time_in_status"}
```

<Tip>
  Configure SLA calculation via `JIRA_SLA_*` environment variables. Set `JIRA_SLA_WORKING_HOURS_ONLY=true` for business hours only.
</Tip>

***

### Get Issue Development Info

Get development information (PRs, commits, branches) linked to a Jira issue.

**Parameters:**

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_key` | `string` | Yes | Jira issue key (e.g., 'PROJ-123') |
| `application_type` | `string` | No | (Optional) Filter by application type (case-sensitive). Examples: 'stash' (Bitbucket Server), 'bitbucket', 'GitHub', 'githube' (GitHub Enterprise Server), 'GitLab'. If omitted, types are discovered automatically. |
| `data_type` | `string` | No | (Optional) Filter by data type. Examples: 'pullrequest', 'branch', 'repository' |

***

### Get Issues Development Info

Get development information for multiple Jira issues.

**Parameters:**

## Jira Forms & Metrics (continued 2)

| Parameter | Type | Required | Description |
| - | - | - | - |
| `issue_keys` | `string` | Yes | Comma-separated list of Jira issue keys (e.g., 'PROJ-123,PROJ-456') |
| `application_type` | `string` | No | (Optional) Filter by application type (case-sensitive). Examples: 'stash' (Bitbucket Server), 'bitbucket', 'GitHub', 'githube' (GitHub Enterprise Server), 'GitLab'. If omitted, types are discovered automatically. |
| `data_type` | `string` | No | (Optional) Filter by data type. Examples: 'pullrequest', 'branch', 'repository' |

***

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
