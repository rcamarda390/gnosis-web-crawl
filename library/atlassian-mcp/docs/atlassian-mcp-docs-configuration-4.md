---
title: "Configuration: Jira Key Validation"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/configuration.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Configuration: Jira Key Validation."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration-3.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration-5.md
---

# Configuration

> Source: https://mcp-atlassian.soomiles.com/docs/configuration.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration: Jira Key Validation.

## Jira Key Validation

Jira tools validate their issue_key / project_key arguments before calling the
API. The defaults match the Cloud key format, which cannot be changed. On Server/Data
Center the format is an instance setting (jira.projectkey.pattern), so widen these
patterns if your instance allows keys the defaults reject — a leading digit, a single
character, or lowercase. An invalid regex is ignored (a warning is logged) and the
default is kept. Both are read once at startup.

| Variable | Description |
| - | - |
| JIRA_ISSUE_KEY_PATTERN | Regex accepted for issue_key arguments (default: ^[A-Z][A-Z0-9_]+-\d+(?:-\d+)*$) |
| JIRA_PROJECT_KEY_PATTERN | Regex accepted for project_key arguments (default: ^[A-Z][A-Z0-9_]+$) |

```bash theme={null}
# Data Center instance whose project keys may start with a digit (e.g. 4ME-123)
JIRA_ISSUE_KEY_PATTERN=^[A-Z0-9][A-Z0-9_]*-\d+(?:-\d+)*$
JIRA_PROJECT_KEY_PATTERN=^[A-Z0-9][A-Z0-9_]*$
```

## Server Options

| Variable | Description |
| - | - |
| TRANSPORT | Transport type (stdio, sse, streamable-http) |
| STATELESS | Enable stateless mode for streamable-http (true/false) |
| PORT | Port for HTTP transports (default: 8000) |
| HOST | Host for HTTP transports (default: 0.0.0.0) |
| MCP_SSL_CERTFILE | TLS certificate (PEM) for the server's own HTTPS listener (see [HTTP Transport](by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport.md)) |
| MCP_SSL_KEYFILE | TLS private key (PEM) for the HTTPS listener; must be set together with the certificate |
| READ_ONLY_MODE | Disable write operations (true/false) |
| MCP_ATLASSIAN_FILES_DIR | Directory that confines every server-side file path a tool accepts (attachment uploads, content_file, attachment downloads). Unset = the working directory on stdio, ~/.mcp-atlassian/files on sse/streamable-http. A remote transport refuses to start if this is a filesystem root or a home directory. See [HTTP Transport](https://mcp-atlassian.soomiles.com/http-transport#server-side-file-paths). |
| MCP_VERBOSE | Enable verbose logging (true/false) |
| MCP_VERY_VERBOSE | Enable debug logging (true/false) |
| MCP_LOGGING_STDOUT | Log to stdout instead of stderr (true/false) |
| CONFLUENCE_ATTACHMENT_DOWNLOAD_USE_V1 | Download Confluence attachments via the v1 REST endpoint instead of the legacy /download/ link (removed on Cloud). Unset = auto (v1 on Cloud, legacy on Server/DC); true/false to force. |
| ATLASSIAN_OAUTH_PROXY_ENABLE | Enable OAuth proxy + DCR + /.well-known/* routes (true/false) |
| PUBLIC_BASE_URL | Public base URL for OAuth discovery metadata |
| ATLASSIAN_OAUTH_ALLOWED_CLIENT_REDIRECT_URIS | Comma-separated allowed redirect URI patterns for DCR clients |
| ATLASSIAN_OAUTH_ALLOWED_GRANT_TYPES | Comma-separated grant types allowed during DCR |
| ATLASSIAN_OAUTH_REQUIRE_CONSENT | Require local consent page before upstream redirect (true/false) |

## Server Options (cont. 1)

| Variable | Description |
| - | - |
| IGNORE_HEADER_AUTH | Bypass proxy-injected auth headers. For GCP Cloud Run, AWS ALB deployments where load balancers inject Authorization headers (true/false) |

See [.env.example](https://github.com/sooperset/mcp-atlassian/blob/main/.env.example) for all available options.
