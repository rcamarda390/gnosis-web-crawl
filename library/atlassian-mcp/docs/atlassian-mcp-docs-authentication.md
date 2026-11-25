---
title: "Authentication"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/authentication.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Authentication."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-authentication-2.md
---

# Authentication

> Source: https://mcp-atlassian.soomiles.com/docs/authentication.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Authentication.

> Configure authentication for MCP Atlassian — API tokens, PATs, mTLS, and OAuth 2.0

MCP Atlassian supports four authentication methods depending on your Atlassian deployment type.

## API Token (Cloud) - Recommended

The simplest method for Atlassian Cloud users.

1. Create API Token

Go to [https://id.atlassian.com/manage-profile/security/api-tokens](https://id.atlassian.com/manage-profile/security/api-tokens)

2. Generate Token

Click Create API token, give it a name

3. Copy Token

Copy the token immediately - you won't see it again

Environment variables:

```bash theme={null}
JIRA_URL=https://your-company.atlassian.net
JIRA_USERNAME=your.email@company.com
JIRA_API_TOKEN=your_api_token

CONFLUENCE_URL=https://your-company.atlassian.net/wiki
CONFLUENCE_USERNAME=your.email@company.com
CONFLUENCE_API_TOKEN=your_api_token
```

## Personal Access Token (Server/Data Center)

For Server or Data Center deployments.

1. Access Profile

Go to your profile (avatar) → Profile → Personal Access Tokens

2. Create Token

Click Create token, name it, set expiry

3. Copy Token

Copy the token immediately

Environment variables:

```bash theme={null}
JIRA_URL=https://jira.your-company.com
JIRA_PERSONAL_TOKEN=your_personal_access_token

CONFLUENCE_URL=https://confluence.your-company.com
CONFLUENCE_PERSONAL_TOKEN=your_personal_access_token
```

> [!NOTE]
>
> For multi-user HTTP deployments where clients send their own PATs, follow the
> [Server/DC per-request authentication setup](by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport.md).
> That setup uses non-empty server-side PAT values only to initialize the service
> configuration; each request's Authorization: Token ... value replaces them.

> [!NOTE]
>
> Enterprise CA certificates in the OS trust store (Windows Certificate Store, macOS Keychain, Linux system CAs) are trusted automatically.
> For self-signed certificates not in the OS trust store, set JIRA_SSL_VERIFY=false and/or CONFLUENCE_SSL_VERIFY=false.
> For header-based PAT requests (X-Atlassian-*-Url), this setting applies only to the JIRA_URL/CONFLUENCE_URL origin and to hosts under MCP_ALLOWED_URL_DOMAINS; other request URLs keep certificate verification on.

## Client Certificate (mTLS) (Server/Data Center)

Use mutual TLS when your Jira or Confluence Server/Data Center instance requires a client certificate. This authentication method does not require a username, API token, or personal access token.

Set *_CLIENT_CERT to either a combined certificate-and-private-key PEM, or set it with the matching *_CLIENT_KEY when the certificate and key are separate files:

```bash theme={null}
JIRA_URL=https://jira.your-company.com
JIRA_CLIENT_CERT=/etc/mcp-atlassian/jira-client-cert.pem
JIRA_CLIENT_KEY=/etc/mcp-atlassian/jira-client-key.pem

CONFLUENCE_URL=https://confluence.your-company.com
CONFLUENCE_CLIENT_CERT=/etc/mcp-atlassian/confluence-client-combined.pem
```

In the example, Jira uses separate certificate and key files, while Confluence uses a combined PEM. For a combined PEM, omit *_CLIENT_KEY. The matching JIRA_* and CONFLUENCE_* variables configure each service independently.

In a multi-user deployment, the configured client certificate is attached to every user's request and is sent only to the configured JIRA_URL or CONFLUENCE_URL. Use it to protect the connection (mTLS), and do not let the upstream server or proxy map the certificate to a specific Atlassian account.

> [!WARNING]
>
> Encrypted private keys are not supported. If your key is passphrase-protected, decrypt it first:
>
> ```bash theme={null}
> openssl rsa -in encrypted.key -out decrypted.key
> ```
>
> JIRA_CLIENT_KEY_PASSWORD and CONFLUENCE_CLIENT_KEY_PASSWORD are recognised environment variables but will raise a configuration error at startup if set to a non-empty value.

> [!NOTE]
>
> If your Server/DC instance uses a self-signed or internal CA certificate alongside mTLS, set JIRA_SSL_VERIFY=false and/or CONFLUENCE_SSL_VERIFY=false as well.
