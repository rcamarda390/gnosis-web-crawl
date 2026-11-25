---
title: "Claude Code: How Claude Code uses the helper"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Code: How Claude Code uses the helper."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-2.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-4.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Code: How Claude Code uses the helper.

## How Claude Code uses the helper

| Behavior | Detail |
| - | - |
| Command | Runs in Bash on macOS and Linux and in PowerShell on Windows. It must print only the credential to stdout. Any banner or log line on stdout makes the helper fail. |
| Headers | The value is sent as both Authorization: Bearer <value> and x-api-key: <value>. Bifrost accepts either. |
| Re-run | Claude Code re-runs the helper when its cached value expires, after a 401 or credential error, and when you run /login. |
| Cache lifetime | Set CLAUDE_CODE_API_KEY_HELPER_TTL_MS explicitly. Anthropic's documentation currently gives different defaults for this cache, so do not rely on it. |
| Timeout | Claude Code waits up to 30 seconds for the helper. A helper slower than 10 seconds shows a warning in the prompt bar. |
| Trust | On macOS and Linux, a helper defined in project or local settings runs only after you trust the workspace. Helpers in user or managed settings do not need trust. |

## Use Bifrost CLI SSO (recommended for Enterprise)

bifrost auth print-token prints a current Bifrost session token for the signed-in user. If the access token has expired, the CLI refreshes it with the stored refresh token before printing. Requests are governed by the user's access profile or selected assigned virtual key.

1. Install Bifrost CLI and sign in

Follow [Install the CLI](https://docs.getbifrost.ai/quickstart/cli/getting-started.md#install-the-cli), then:

```bash theme={null}
bifrost context add production --base-url https://bifrost.example.com --use
bifrost auth login
bifrost --context production auth print-token >/dev/null && echo "token OK"
```

2. Configure Claude Code

In ~/.claude/settings.json, merge:

> [tab] macOS / Linux
>
> ```json theme={null}
> {
>   "apiKeyHelper": "~/.bifrost/bin/bifrost --context production auth print-token",
>   "env": {
>     "ANTHROPIC_BASE_URL": "https://bifrost.example.com/anthropic",
>     "CLAUDE_CODE_API_KEY_HELPER_TTL_MS": "900000"
>   }
> }
> ```

> [tab] Windows
>
> ```json theme={null}
> {
>   "apiKeyHelper": "& \"$env:USERPROFILE\\.bifrost\\bin\\bifrost.exe\" --context production auth print-token",
>   "env": {
>     "ANTHROPIC_BASE_URL": "https://bifrost.example.com/anthropic",
>     "CLAUDE_CODE_API_KEY_HELPER_TTL_MS": "900000"
>   }
> }
> ```

* Use the full path to bifrost; the helper shell may not load your interactive PATH.
* Pin --context so the helper does not follow a later bifrost context use.
* Remove ANTHROPIC_AUTH_TOKEN and ANTHROPIC_API_KEY from the same env block and from your shell. Both take precedence over apiKeyHelper.

3. Verify

Start claude and follow Verify requests reach Bifrost. Bifrost logs show the signed-in user for each request.

## Use Bifrost CLI SSO (recommended for Enterprise) (cont. 1)

Bifrost session access tokens are valid for one hour. The refresh token is valid for 30 days and rotates on each refresh. A 15-minute helper cache keeps Claude Code well inside the access-token lifetime, and Claude Code also re-runs the helper after any 401. When the refresh token expires or is revoked, the helper fails until you run bifrost auth login again.

To use a specific assigned virtual key instead of the gateway's default for your user, run bifrost virtual-keys assigned and then bifrost auth select-virtual-key <id>. The selection applies to the context.
