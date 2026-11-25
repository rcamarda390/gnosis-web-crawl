---
title: "Confluence Templates"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/tools/confluence-templates.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Confluence Templates."
relates_to:
---

# Confluence Templates

> Source: https://mcp-atlassian.soomiles.com/docs/tools/confluence-templates.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Confluence Templates.

> List page templates and create pages from them

### List Page Templates

List Confluence page content templates.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| space_key | string | No | Optional space key to list templates defined in that space. When omitted, global templates are returned. |
| limit | integer | No | Maximum number of templates to return. |

> [!WARNING]
>
> This tool is only available for Confluence Cloud. Calling it on Server/Data Center raises ValueError because those deployments do not expose the template REST API.

### Get Page Template

Get a Cloud page template by ID, including its storage-format body.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| template_id | string | Yes | The ID of the template to retrieve. |

> [!WARNING]
>
> This tool is only available for Confluence Cloud. Calling it on Server/Data Center raises ValueError because those deployments do not expose the template REST API.

### Create Page from Template

Create a new Cloud page pre-populated with a template's body.

> [!NOTE]
>
> This is a write tool. Disabled when READ_ONLY_MODE=true.

Parameters:

| Parameter | Type | Required | Description |
| - | - | - | - |
| space_key | string | Yes | Key of the space in which to create the page. |
| title | string | Yes | Title for the new page. |
| template_id | string | Yes | ID of the template to use as the page body. |
| parent_id | string | No | Optional ID of the parent page. |

> [!WARNING]
>
> This tool is only available for Confluence Cloud. Calling it on Server/Data Center raises ValueError because those deployments do not expose the template REST API.
