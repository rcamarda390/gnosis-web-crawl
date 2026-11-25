---
title: "Claude Code: Connect Claude Code"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Code: Connect Claude Code."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-4.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-6.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Code: Connect Claude Code.

## Connect Claude Code

Claude Code takes the gateway URL only from machine-level managed settings: /login has no field to type it in. An administrator first deploys these two keys to each developer machine, through MDM or the per-OS [managed-settings.json file](https://code.claude.com/docs/en/managed-settings#delivery-mechanisms):

```json theme={null}
{
  "forceLoginMethod": "gateway",
  "forceLoginGatewayUrl": "https://bifrost.example.com/gateway/claude-code"
}
```

The developer then runs /login in Claude Code, presses Enter on the Cloud gateway screen (which shows the preconfigured URL), and completes the browser sign-in below.

## What happens at sign-in

1. Claude Code opens https://bifrost.example.com/oauth/device?user_code=XXXX-XXXX. The developer checks that the code matches the terminal and selects Continue.
2. Bifrost shows its OAuth consent page for Claude Code. The developer picks an identity:

   * Virtual key: paste a Bifrost virtual key. Requests then run under that key's budgets, rate limits and model access.
   * Signed-in account: available when an identity provider is configured (Enterprise).
   * Anonymous session: only offered to a signed-in dashboard user while *Enforce authentication on inference* is off.

   If the developer did not start this sign-in, or the code does not match their terminal, they select This wasn't me - deny. Claude Code's next poll is refused with access_denied and the sign-in ends at once instead of waiting for the code to expire.
3. The browser confirms the sign-in, and Claude Code receives its token.

Claude Code never receives the virtual key itself. It gets a signed token bound to the key (audience https://bifrost.example.com/gateway/claude-code, so it is refused on /mcp), which Bifrost resolves back to the key on every request. Access tokens last for the configured access_token_ttl (10 minutes by default, set under Settings → Gateways and shared with MCP OAuth), and Claude Code refreshes them silently.

> [!NOTE]
>
> Deactivating or deleting the key, or deactivating the user, cuts the session off on the next request: Bifrost re-checks the identity on every call. Revoking the grant under OAuth grants, or signing out with /logout, stops the session from refreshing, but the access token Claude Code already holds keeps working until it expires, for up to the access_token_ttl in effect when it was issued. To cut a session off immediately, deactivate the key or the user. Lowering access_token_ttl shortens the window only for tokens issued after the change, including on refresh.

## Who can approve a sign-in

By default only someone signed in to the Bifrost dashboard can approve a sign-in, so every approval is tied to a Bifrost account. With an identity provider (Enterprise), the consent page sends a signed-out developer through SSO first, so this needs no extra setup.

When developers sign in with a virtual key and have no Bifrost dashboard account (the usual OSS setup), turn on Allow Temp Token Auth Links under Settings → Gateways. The sign-in link then carries a short-lived token, valid only for that one sign-in, that lets them approve it with their key. It is the same setting as client.mcp_enable_temp_token_auth on the MCP page, so it also applies to MCP OAuth consent and MCP per-user headers pages. Anonymous sessions still require a signed-in dashboard user.

On an OSS deployment with no admin account yet, or with dashboard authentication disabled, the setup lock refuses the consent page until dashboard authentication is enabled, whatever this setting says.
