---
title: "Configuration: Connection Settings"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/configuration.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Configuration: Connection Settings."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration-3.md
---

# Configuration

> Source: https://mcp-atlassian.soomiles.com/docs/configuration.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration: Connection Settings.

## Connection Settings

| Variable | Description |
| - | - |
| JIRA_URL | Jira instance URL |
| JIRA_USERNAME | Jira username (email for Cloud) |
| JIRA_API_TOKEN | Jira API token (Cloud) |
| JIRA_PERSONAL_TOKEN | Jira Personal Access Token (Server/DC) |
| JIRA_CLIENT_CERT | Jira mTLS client certificate PEM path (Server/DC), combined or certificate-only |
| JIRA_CLIENT_KEY | Jira mTLS private key PEM path when the certificate is separate (Server/DC) |
| JIRA_CLIENT_KEY_PASSWORD | Not supported for encrypted private keys; decrypt the key before use |
| JIRA_SSL_VERIFY | SSL verification (true/false) |
| CONFLUENCE_URL | Confluence instance URL |
| CONFLUENCE_USERNAME | Confluence username (email for Cloud) |
| CONFLUENCE_API_TOKEN | Confluence API token (Cloud) |
| CONFLUENCE_PERSONAL_TOKEN | Confluence Personal Access Token (Server/DC) |
| CONFLUENCE_CLIENT_CERT | Confluence mTLS client certificate PEM path (Server/DC), combined or certificate-only |
| CONFLUENCE_CLIENT_KEY | Confluence mTLS private key PEM path when the certificate is separate (Server/DC) |
| CONFLUENCE_CLIENT_KEY_PASSWORD | Not supported for encrypted private keys; decrypt the key before use |
| CONFLUENCE_SSL_VERIFY | SSL verification (true/false) |
| MCP_ATLASSIAN_USE_SYSTEM_TRUSTSTORE | Use OS native trust store (true/false, default: true) |
| REQUESTS_CA_BUNDLE | Path to a PEM CA bundle file (or OpenSSL hashed CA directory) used to verify Jira and Confluence certificates. Applies to every auth mode, including PAT and OAuth sessions. See Private CA bundle |
| CURL_CA_BUNDLE | Fallback for REQUESTS_CA_BUNDLE; used only when REQUESTS_CA_BUNDLE is unset or empty |
| MCP_ATLASSIAN_VALIDATION_CACHE_TTL | Multi-user credential validation cache lifetime in seconds (0 disables, default: 300) |
| MCP_ATLASSIAN_VALIDATION_CACHE_MAXSIZE | Maximum cached multi-user credential validations (default: 100) |

## Connection Settings (cont. 1)

> [!WARNING]
>
> Encrypted private keys are not supported. Setting JIRA_CLIENT_KEY_PASSWORD or
> CONFLUENCE_CLIENT_KEY_PASSWORD to a non-empty value will raise a configuration error
> at startup. Decrypt the key first:
>
> ```bash theme={null}
> openssl rsa -in encrypted.key -out decrypted.key
> ```

## Private CA bundle

When REQUESTS_CA_BUNDLE (or, if that is unset, CURL_CA_BUNDLE) is set and SSL
verification is on, the Jira and Confluence sessions verify server certificates
against that bundle instead of the default CA set. This also covers PAT and OAuth
sessions, which ignore other environment-provided requests settings so that
.netrc cannot override explicit credentials. Because the bundle replaces the
default CAs, it must also contain the public roots if you connect to Atlassian
Cloud.

The path must be an existing file or directory. If it is not, the Jira or
Confluence client refuses to start with `CA bundle configuration is invalid; see
server logs.` and the offending path is logged server-side only. The check runs
when the client is created, so check the server logs if the first tool call fails
this way. The variables have no effect when JIRA_SSL_VERIFY or
CONFLUENCE_SSL_VERIFY is false.

For the OAuth proxy paths, which use httpx, also set SSL_CERT_FILE to the same
bundle. See [HTTP Transport](by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport.md) for the
HTTPS listener setup (MCP_SSL_CERTFILE / MCP_SSL_KEYFILE), which requires
MCP_ATLASSIAN_USE_SYSTEM_TRUSTSTORE=false and usually goes together with a
private CA bundle.
