---
title: "Claude Code: Verify requests reach Bifrost"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Code: Verify requests reach Bifrost."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-6.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-8.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Code: Verify requests reach Bifrost.

## Verify requests reach Bifrost

1. Start claude from a new terminal.
2. Run /status. On the Status tab, confirm:
   * Anthropic base URL shows your Bifrost URL ending in /anthropic.
   * The credential line names ANTHROPIC_AUTH_TOKEN or apiKeyHelper, not a claude.ai Login method.
3. Send a short prompt and confirm a normal response.
4. In the Bifrost dashboard, open Logs and confirm the request appears with the expected virtual key or user, provider, and model.

If /status shows no Anthropic base URL, the variable did not reach the session. If it shows a claude.ai login, the Bifrost credential is missing or outranked; see Credential precedence.

## Credential precedence

Claude Code chooses one credential, in this order (abbreviated from [Anthropic's authentication precedence](https://code.claude.com/docs/en/authentication#authentication-precedence)):

1. Cloud-provider credentials, when CLAUDE_CODE_USE_BEDROCK, CLAUDE_CODE_USE_VERTEX, or CLAUDE_CODE_USE_FOUNDRY is set
2. ANTHROPIC_AUTH_TOKEN
3. ANTHROPIC_API_KEY
4. apiKeyHelper
5. CLAUDE_CODE_OAUTH_TOKEN, Anthropic profiles, and the claude.ai login from /login

Settings files apply in this order, highest first: managed settings, --settings on the command line, .claude/settings.local.json, .claude/settings.json, then ~/.claude/settings.json. A value in a settings-file env block overrides the same variable exported in your shell.

> [!WARNING]
>
> bifrost configure claude writes a virtual key to ANTHROPIC_AUTH_TOKEN in ~/.claude/settings.json. While that value is present, it outranks the SSO apiKeyHelper that bifrost claude injects, so requests use the virtual key instead of your SSO identity. Run bifrost unconfigure claude before switching to SSO.

## Caveats

* Unset CLAUDE_CODE_USE_* variables. Any of them routes Claude Code to that cloud provider instead of ANTHROPIC_BASE_URL.
* Managed login policy. If managed settings set forceLoginMethod or forceLoginOrgUUID, Claude Code refuses ANTHROPIC_AUTH_TOKEN, ANTHROPIC_API_KEY, and apiKeyHelper at startup. An administrator must remove those keys to use Bifrost credentials.
* Restrict destinations centrally. Administrators can set allowedProviders to ["customEndpoint"] and pin ANTHROPIC_BASE_URL in managed settings so Claude Code only reaches Bifrost. See [Restrict which API providers a machine may use](https://code.claude.com/docs/en/authentication#restrict-which-api-providers-a-machine-may-use).
* Features that need a claude.ai login. Remote Control and voice dictation are unavailable while a gateway credential is active.
* Credential storage. Keep credentials in user or local settings, or behind apiKeyHelper. Bifrost CLI stores SSO tokens and virtual keys in the operating-system keyring.
* Background traffic. Claude Code still sends nonessential traffic, such as update checks and telemetry, outside the gateway. Set CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1 on networks that only allow egress to Bifrost; this also disables auto-updates.

> [!NOTE]
>
> Bifrost's Settings → Client Settings → Allowed Headers list controls CORS responses for browser-based clients. The Claude Code CLI does not send CORS preflight requests and does not require changes to this list.
