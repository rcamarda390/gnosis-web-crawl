---
title: "HTTP Transport: TLS (HTTPS Listener) (cont. 1)"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/http-transport.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use HTTP Transport: TLS (HTTPS Listener) (cont. 1)."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport.md
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-http-transport-3.md
---

# HTTP Transport

> Source: https://mcp-atlassian.soomiles.com/docs/http-transport.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HTTP Transport: TLS (HTTPS Listener) (cont. 1).

## TLS (HTTPS Listener) (cont. 1)

> [!NOTE]
>
> Remember to update client configuration to https:// URLs once the listener
> serves TLS — the examples elsewhere on this page use http://.

> [!NOTE]
>
> Certificate and key must be provided together — setting only one aborts startup.
> These options configure the server's *own* listener certificate; they are
> unrelated to the client-side *_CLIENT_CERT mTLS options used when connecting
> to Atlassian. The key must be unencrypted, and the certificate is loaded once at
> startup — rotation requires a restart. Under stdio there is no network
> listener, so the options are ignored with a warning.

## Host and Origin checks

When header-less requests are served with the operator's global credentials
(ALLOW_GLOBAL_CRED_FALLBACK=true or IGNORE_HEADER_AUTH=true), the server
checks two headers. A request with an Origin header gets 403 unless the
origin is on this machine (localhost, 127.0.0.1, [::1]) or listed in
FASTMCP_HTTP_ALLOWED_ORIGINS, whatever address it arrives on. Requests
without Origin, such as MCP clients and proxies, pass. A request that
arrives on a loopback address also gets 421 unless its Host is local.
This stops a web page in a browser from acting with the credentials the
listener holds. Other deployments keep FastMCP's default, which does not
check these headers.

| Variable | Effect |
| - | - |
| FASTMCP_HTTP_HOST_ORIGIN_PROTECTION | Setting it replaces the default above with FastMCP's own behaviour. true checks Host and Origin on every address. auto checks loopback requests. false turns the checks off. |
| FASTMCP_HTTP_ALLOWED_HOSTS | JSON list of extra hostnames to accept, for example ["mcp.example.com"]. While the check is on, setting it also checks requests on non-loopback addresses. |
| FASTMCP_HTTP_ALLOWED_ORIGINS | JSON list of extra browser origins, for example ["https://mcp.example.com"]. A browser client served from the proxy's hostname needs it. |

A reverse proxy on the same host that forwards to 127.0.0.1 and passes the
public hostname in Host needs that hostname in FASTMCP_HTTP_ALLOWED_HOSTS.

## Server-side file paths

Some tools accept a path on the server's filesystem: confluence_upload_attachment(s)
and jira_update_issue (attachments) read a file and upload it, and
confluence_create_page / confluence_update_page read content_file. Over HTTP the
caller is remote, so these paths are confined to one directory:

* MCP_ATLASSIAN_FILES_DIR when set.
* Otherwise ~/.mcp-atlassian/files for the user running the server (created on start).
  The process working directory is not used on sse / streamable-http, because it
  depends on how the server was started (/ for a systemd system unit, $HOME for a
  user unit or a shell).

The server refuses to start on a remote transport if MCP_ATLASSIAN_FILES_DIR is a
filesystem root or a home directory. Put only files you intend callers to upload in this
directory. In multi-user deployments every caller shares it, so prefer the base64
content inputs and leave the directory empty when you can.

On stdio (a local client) the boundary stays the working directory unless
MCP_ATLASSIAN_FILES_DIR is set, so existing local setups keep working.
Many desktop clients start the server in your home directory or in /. The server
then logs a warning at start, because a tool call, possibly steered by instructions in
a page or issue it read, can upload any file you can read. Set
MCP_ATLASSIAN_FILES_DIR to a dedicated directory to narrow it.

## systemd

Set both the working directory and the files directory explicitly. Without
WorkingDirectory=, a system unit starts in / (see systemd.exec(5)).

```ini theme={null}
[Service]
User=mcp-atlassian
WorkingDirectory=/srv/mcp-atlassian
Environment=MCP_ATLASSIAN_FILES_DIR=/srv/mcp-atlassian/files
EnvironmentFile=/etc/mcp-atlassian.env
ExecStart=/usr/local/bin/uvx mcp-atlassian --transport streamable-http --port 9000
```

Keep secrets such as .env files outside both directories.
