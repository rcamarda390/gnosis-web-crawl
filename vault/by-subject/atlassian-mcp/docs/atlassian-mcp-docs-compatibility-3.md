---
title: "AI Platform Compatibility: Vertex AI / Google ADK"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/compatibility.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use AI Platform Compatibility: Vertex AI / Google ADK."
relates_to: ["atlassian-mcp-docs-compatibility", "atlassian-mcp-docs-compatibility-2"]
---

# AI Platform Compatibility

> Source: https://mcp-atlassian.soomiles.com/docs/compatibility.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AI Platform Compatibility: Vertex AI / Google ADK.

## Vertex AI / Google ADK

Vertex AI enforces strict JSON Schema validation. The automatic `anyOf` flattening resolves the `INVALID_ARGUMENT` errors previously reported with Google ADK.

If you encounter schema errors, ensure you are running the latest version:

```bash theme={null}
uvx mcp-atlassian@latest
```

## ChatGPT

ChatGPT's MCP integration has reported vague "violates guidelines" errors. This may be related to schema validation but no specific diagnostics are available. If you encounter this, please [open an issue](https://github.com/sooperset/mcp-atlassian/issues) with the exact error message.

## HTTP Transport

For platforms that require HTTP transport (e.g., remote deployments, gateways), see the [HTTP Transport](/docs/http-transport) guide.

## Cloud vs Server/Data Center

MCP Atlassian supports both Atlassian Cloud and Server/Data Center deployments, but some features differ between platforms.

## Authentication Methods

| Method | Cloud | Server/DC |
| - | - | - |
| API Token (username + token) | Yes | Yes (username + password) |
| Personal Access Token (PAT) | No | Yes |
| OAuth 2.0 | Yes (3LO) | Yes (Application Links) |
| BYOT (Bring Your Own Token) | Yes | Yes |

## Tool Availability

| Tool | Cloud | Server/DC | Notes |
| - | - | - | - |
| `jira_batch_get_changelogs` | Yes | No | Cloud-only changelog API |
| `jira_get_issue_proforma_forms` | Yes | No | Cloud-only (requires cloud\_id for Forms API) |
| `jira_get_service_desk_queues` | Yes | Yes | Requires Jira Service Management |
| `confluence_get_page_views` | Yes | No | Cloud-only analytics API |
| `confluence_check_content_permissions` | Yes | No | Cloud-only content permissions API |
| `confluence_get_space_permissions` | Yes | No | Cloud-only space permissions API |
| `confluence_search_user` | Yes (CQL) | Yes (group member fallback) | Server/DC uses group member API; specify `group_name` |

## Content Format Differences

| Feature | Cloud | Server/DC |
| - | - | - |
| Issue descriptions | ADF (Atlassian Document Format) | Wiki markup |
| Confluence pages | Storage format (XHTML) | Storage format (XHTML) |
| Markdown input | Auto-converted to ADF | Auto-converted to wiki markup |
| Rich text rendering | ADF JSON | Wiki markup |

<Tip>
  MCP Atlassian handles format conversion automatically — you always write in Markdown regardless of platform. The tools convert to the appropriate format (ADF for Cloud, wiki markup for Server/DC).
</Tip>

## API Differences

| Aspect | Cloud | Server/DC |
| - | - | - |
| Base URL | `*.atlassian.net` | Custom domain |
| API version | REST API v2 + v3 | REST API v2 |
| User identifiers | `accountId` | `username` or `userKey` |
| Rate limiting | Enforced (\~100 req/min) | Instance-dependent |
| Webhooks | Cloud-managed | Self-managed |

<Warning>
  When switching between Cloud and Server/DC, custom field IDs will be different. Use `jira_search_fields` to discover the correct field IDs for your instance.
</Warning>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
