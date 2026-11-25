---
title: "Troubleshooting: Keep Remote Control with the HTTPS proxy route"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Troubleshooting: Keep Remote Control with the HTTPS proxy route."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting.md
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-3.md
  - by-subject/headroom/docs/headroom-docs-content-docs-troubleshooting-5.md
---

# Troubleshooting

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/troubleshooting.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Troubleshooting: Keep Remote Control with the HTTPS proxy route.

## Keep Remote Control with the HTTPS proxy route

Leave ANTHROPIC_BASE_URL unset, so the host check passes, and reach Headroom through HTTPS_PROXY instead — the [enterprise proxy path](https://code.claude.com/docs/en/network-config) Claude Code supports. A local [mitmproxy](https://mitmproxy.org/) decrypts api.anthropic.com only, with its CA trusted through NODE_EXTRA_CA_CERTS, and an addon hands the /v1/messages* calls to Headroom. Every other host, including claude.ai where the Remote Control bridge lives, stays a raw tunnel, and subscription auth is untouched.

```bash
mitmdump --listen-host 127.0.0.1 --listen-port 8790 \
  --allow-hosts '^api\.anthropic\.com(:443)?$' \
  -s examples/claude_code_remote_control/route_to_headroom.py
```

```json
{
  "env": {
    "HTTPS_PROXY": "http://127.0.0.1:8790",
    "NO_PROXY": "localhost,127.0.0.1,::1",
    "NODE_EXTRA_CA_CERTS": "/Users/you/.mitmproxy/mitmproxy-ca-cert.pem"
  },
  "remoteControlAtStartup": true
}
```

Start Headroom without the proxy variables

  Headroom's upstream client honours HTTPS_PROXY. When the Headroom proxy is started by a Claude Code hook (headroom init hook ensure), it inherits Claude Code's environment, so its own upstream calls would come back through mitmproxy. Prefix those hook commands with env -u HTTPS_PROXY -u HTTP_PROXY -u NODE_EXTRA_CA_CERTS. The addon also marks the requests it redirects, so a second pass goes straight to Anthropic instead of looping.

Remove ANTHROPIC_BASE_URL from your shell and every active Claude settings scope,
including ~/.claude/settings.json, project .claude/settings.json, and project
.claude/settings.local.json. A project-scoped headroom init claude writes it to
the last file, so removing only the user setting can leave Remote Control disabled.
Keep the other environment entries and hooks intact.

Full setup, verification steps, caveats and rollback: [examples/claude_code_remote_control](https://github.com/headroomlabs-ai/headroom/tree/main/examples/claude_code_remote_control).

## Why the Unix socket route does not help

ANTHROPIC_UNIX_SOCKET satisfies the host check above, so it looks like a way to keep a first-party base URL while routing through Headroom. It does not work, and the reason is worth recording so nobody re-derives it.

That variable is reserved for claude ssh, where the process on the other end of the socket supplies credentials. Claude Code 2.1.198 carries the diagnostic verbatim:

```
ANTHROPIC_UNIX_SOCKET is set (claude ssh remote), and the local proxy is API-key-authed.
```

Setting it therefore makes Claude Code classify the session as API-key auth. Remote Control separately requires *claude.ai subscription* auth — the binary's eligibility messages include Remote Control requires claude.ai subscription auth. — so the one variable opens the host gate and closes the subscription gate at the same time.

Confirmed on Linux against Claude Code 2.1.198 with headroom proxy --uds and no API key set. The session starts with:

```
⚠ claude.ai connectors are disabled because ANTHROPIC_API_KEY or another auth source is set
  and takes precedence over your claude.ai login
```

sends Not logged in · Please run /login, and after a successful subscription login still fails inside the SDK, because nothing ever attached a credential:

```
API invalid_api_key: Could not resolve authentication method. Expected one of apiKey,
authToken, credentials, config, or profile to be set.
```

No proxy-side change can repair this: the eligibility decision happens in the client before any request is made.
