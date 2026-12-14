---
title: "Claude Code: Use your own credential script"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Claude Code: Use your own credential script."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-3.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-5.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Claude Code: Use your own credential script.

## Use your own credential script

Any command that prints a credential Bifrost accepts works as a helper:

| Credential | Accepted by | Notes |
| - | - | - |
| Virtual key (sk-bf-*) | OSS and Enterprise | Fetch it from a vault or secrets manager instead of storing it in settings. |
| Identity-provider access token (JWT) | Enterprise with [User Provisioning](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md) | Must be issued by the configured identity provider for Bifrost's client or audience. Bifrost validates it and attributes the request to the matching user. |

Example for a virtual key stored in HashiCorp Vault:

```bash ~/bin/bifrost-credential.sh theme={null}
#!/bin/bash
set -euo pipefail
vault kv get -field=virtual_key secret/bifrost/claude-code
```

```bash theme={null}
chmod 700 ~/bin/bifrost-credential.sh
```

```json ~/.claude/settings.json theme={null}
{
  "apiKeyHelper": "~/bin/bifrost-credential.sh",
  "env": {
    "ANTHROPIC_BASE_URL": "https://bifrost.example.com/anthropic",
    "CLAUDE_CODE_API_KEY_HELPER_TTL_MS": "900000"
  }
}
```

For an identity-provider token, replace the vault command with your provider's token command. Set CLAUDE_CODE_API_KEY_HELPER_TTL_MS below the token lifetime, and make the script exit non-zero when it cannot produce a token.

> [!WARNING]
>
> Send only one credential type per request. If you also send a virtual key, for example through ANTHROPIC_CUSTOM_HEADERS: x-bf-vk: ..., alongside an identity-provider JWT, Bifrost applies the gateway's [dual-credential policy](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md): it uses the JWT identity by default, and can instead prefer the virtual key or reject the request.

## Sign in with /login (Cloud gateway)

Instead of handing every developer a virtual key, you can let them sign in to Bifrost from inside Claude Code. Bifrost serves Claude Code's gateway sign-in protocol under /gateway/claude-code: the developer runs /login, picks Cloud gateway, confirms a code in the browser, and chooses which identity to use. Claude Code then sends a short-lived token that it refreshes on its own. The virtual key itself never reaches the laptop; Claude Code keeps only its gateway session (access and refresh token) in the machine's secure storage, and that session can be revoked from Bifrost.

## Enable it

> [tab] Web UI
>
> Go to Settings → Gateways, set the Issuer URL (Bifrost's stable public URL), turn on Enable Claude Code sign-in and save. The page shows the URL to give developers.

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "oauth2_server_config": {
>       "issuer_url": "https://bifrost.example.com",
>       "gateways": {
>         "claude_code": {
>           "enabled": true
>         }
>       }
>     }
>   }
> }
> ```

issuer_url is required. It is the same issuer the [MCP OAuth server](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md) uses, but the gateway does not depend on mcp_server_auth_mode: /mcp can stay on header authentication.

Claude Code only signs in to a gateway that:

* is served over https:// (plain http:// is accepted only on localhost, 127.0.0.1 or ::1), and
* resolves to a private network address (RFC 1918, loopback, link-local, CGNAT or IPv6 ULA). Developers going through a corporate HTTPS proxy should add the Bifrost host to NO_PROXY.

On first connect Claude Code shows the TLS certificate fingerprint and asks the developer to trust it, then pins it, so serve the same certificate from every node behind the hostname.
