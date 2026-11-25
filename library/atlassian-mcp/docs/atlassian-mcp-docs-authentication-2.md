---
title: "Authentication: Client Certificate (mTLS) (Server/Data Center) (cont. 1)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/authentication.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Authentication: Client Certificate (mTLS) (Server/Data Center) (cont. 1)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-authentication.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-authentication-3.md
---

# Authentication

> Source: https://mcp-atlassian.soomiles.com/docs/authentication.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Authentication: Client Certificate (mTLS) (Server/Data Center) (cont. 1).

## Client Certificate (mTLS) (Server/Data Center) (cont. 1)

> [!NOTE]
>
> When using mTLS as the sole authentication method, MCP clients that connect without an Authorization header (such as a locally running OpenCode instance) will be rejected by default. Set ALLOW_GLOBAL_CRED_FALLBACK=true to allow the server to use the configured certificate credentials for requests that carry no per-request auth header:
>
> ```bash theme={null}
> ALLOW_GLOBAL_CRED_FALLBACK=true
> ```
>
> Only set this when the server is not exposed to untrusted callers, as it allows any unauthenticated client to transact under the operator's certificate identity.

## OAuth 2.0 (Cloud) - Advanced

OAuth 2.0 provides enhanced security features but requires more setup. For most users, API Token authentication is simpler and sufficient.

## Setup Steps

1. Create OAuth App

Go to [Atlassian Developer Console](https://developer.atlassian.com/console/myapps/) and create an "OAuth 2.0 (3LO) integration" app

2. Configure Permissions

Add scopes for Jira/Confluence as needed

3. Set Callback URL

Set to http://localhost:8080/callback

4. Run Setup Wizard

```bash theme={null}
# Using uvx
uvx mcp-atlassian --oauth-setup -v

# Or using Docker
docker run --rm -i \
  -p 8080:8080 \
  -v "${HOME}/.mcp-atlassian:/home/app/.mcp-atlassian" \
  ghcr.io/sooperset/mcp-atlassian:latest --oauth-setup -v
```

5. Complete Authorization

Follow prompts for Client ID, Secret, URI, and Scope, then complete browser authorization

Environment variables (after setup):

```bash theme={null}
JIRA_URL=https://your-company.atlassian.net
CONFLUENCE_URL=https://your-company.atlassian.net/wiki
ATLASSIAN_OAUTH_CLOUD_ID=your_cloud_id_from_wizard
ATLASSIAN_OAUTH_CLIENT_ID=your_oauth_client_id
ATLASSIAN_OAUTH_CLIENT_SECRET=your_oauth_client_secret
ATLASSIAN_OAUTH_REDIRECT_URI=http://localhost:8080/callback
ATLASSIAN_OAUTH_SCOPE=read:jira-work write:jira-work read:confluence-content.all write:confluence-content offline_access
```

> [!WARNING]
>
> Include offline_access in your scope to allow automatic token refresh.

#### Confluence Cloud granular scopes

On Cloud, OAuth requests go through the api.atlassian.com gateway. Atlassian
has removed most Confluence v1 REST endpoints there (410 Gone), so the server
uses the v2 REST API for those operations. v2 endpoints accept only granular
scopes: with classic scopes such as read:confluence-content.all alone they
answer 401 scope does not match.

Add the granular scopes to your app in the developer console (Permissions,
Confluence API, Granular scopes), list them in ATLASSIAN_OAUTH_SCOPE, and
authorize again so the token carries them.

## Setup Steps (cont. 1)

| Scope | Needed for |
| - | - |
| read:page:confluence | Reading pages, page history and diffs, page labels, the space page tree |
| read:space:confluence | Listing spaces and resolving a space key |
| read:comment:confluence | Reading footer and inline comments |
| read:attachment:confluence | Listing and reading attachments |
| read:hierarchical-content:confluence | Listing a page's children |
| write:page:confluence | Creating, updating and moving pages, setting the page emoji |
| delete:page:confluence | Deleting pages |
| write:comment:confluence | Adding comments and replies |
| delete:attachment:confluence | Deleting attachments |

Keep the classic scopes as well. Search and a few writes (adding a label,
uploading an attachment) still use v1 endpoints that remain on the gateway.
A read-only setup needs only the read: rows.
