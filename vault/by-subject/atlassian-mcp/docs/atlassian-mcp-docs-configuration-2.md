---
title: "Configuration: Connection Settings"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/configuration.md
last_reviewed: 2026-10-06
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-10-06"
task: "Use Configuration: Connection Settings."
relates_to: ["atlassian-mcp-docs-configuration", "atlassian-mcp-docs-configuration-3"]
---

# Configuration

> Source: https://mcp-atlassian.soomiles.com/docs/configuration.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Configuration: Connection Settings.

## Connection Settings

| Variable | Description |
| - | - |
| `JIRA_URL` | Jira instance URL |
| `JIRA_USERNAME` | Jira username (email for Cloud) |
| `JIRA_API_TOKEN` | Jira API token (Cloud) |
| `JIRA_PERSONAL_TOKEN` | Jira Personal Access Token (Server/DC) |
| `JIRA_CLIENT_CERT` | Jira mTLS client certificate PEM path (Server/DC), combined or certificate-only |
| `JIRA_CLIENT_KEY` | Jira mTLS private key PEM path when the certificate is separate (Server/DC) |
| `JIRA_CLIENT_KEY_PASSWORD` | Not supported for encrypted private keys; decrypt the key before use |
| `JIRA_SSL_VERIFY` | SSL verification (`true`/`false`) |
| `CONFLUENCE_URL` | Confluence instance URL |
| `CONFLUENCE_USERNAME` | Confluence username (email for Cloud) |
| `CONFLUENCE_API_TOKEN` | Confluence API token (Cloud) |
| `CONFLUENCE_PERSONAL_TOKEN` | Confluence Personal Access Token (Server/DC) |
| `CONFLUENCE_CLIENT_CERT` | Confluence mTLS client certificate PEM path (Server/DC), combined or certificate-only |
| `CONFLUENCE_CLIENT_KEY` | Confluence mTLS private key PEM path when the certificate is separate (Server/DC) |
| `CONFLUENCE_CLIENT_KEY_PASSWORD` | Not supported for encrypted private keys; decrypt the key before use |
| `CONFLUENCE_SSL_VERIFY` | SSL verification (`true`/`false`) |
| `MCP_ATLASSIAN_USE_SYSTEM_TRUSTSTORE` | Use OS native trust store (`true`/`false`, default: `true`) |
| `MCP_ATLASSIAN_VALIDATION_CACHE_TTL` | Multi-user credential validation cache lifetime in seconds (`0` disables, default: `300`) |
| `MCP_ATLASSIAN_VALIDATION_CACHE_MAXSIZE` | Maximum cached multi-user credential validations (default: `100`) |

<Warning>
  Encrypted private keys are not supported. Setting `JIRA_CLIENT_KEY_PASSWORD` or
  `CONFLUENCE_CLIENT_KEY_PASSWORD` to a non-empty value will raise a configuration error
  at startup. Decrypt the key first:

  ```bash theme={null}
  openssl rsa -in encrypted.key -out decrypted.key
  ```
</Warning>

## Filtering Options

| Variable | Description | Example |
| - | - | - |
| `JIRA_PROJECTS_FILTER` | Limit to specific Jira projects | `PROJ,DEV,SUPPORT` |
| `CONFLUENCE_SPACES_FILTER` | Limit to specific Confluence spaces | `DEV,TEAM,DOC` |
| `ENABLED_TOOLS` | Enable only specific tools | `confluence_search,jira_get_issue` |
| `TOOLSETS` | Enable tool groups (see [Toolset Filtering](#toolset-filtering)) | `default`, `legacy`, `all`, `default,jira_agile` |

## Jira Key Validation

Jira tools validate their `issue_key` / `project_key` arguments before calling the
API. The defaults match the Cloud key format, which cannot be changed. On Server/Data
Center the format is an instance setting (`jira.projectkey.pattern`), so widen these
patterns if your instance allows keys the defaults reject — a leading digit, a single
character, or lowercase. An invalid regex is ignored (a warning is logged) and the
default is kept. Both are read once at startup.

| Variable | Description |
| - | - |
| `JIRA_ISSUE_KEY_PATTERN` | Regex accepted for `issue_key` arguments (default: `^[A-Z][A-Z0-9_]+-\d+(?:-\d+)*$`) |
| `JIRA_PROJECT_KEY_PATTERN` | Regex accepted for `project_key` arguments (default: `^[A-Z][A-Z0-9_]+$`) |

```bash theme={null}
# Data Center instance whose project keys may start with a digit (e.g. 4ME-123)
JIRA_ISSUE_KEY_PATTERN=^[A-Z0-9][A-Z0-9_]*-\d+(?:-\d+)*$
JIRA_PROJECT_KEY_PATTERN=^[A-Z0-9][A-Z0-9_]*$
```
