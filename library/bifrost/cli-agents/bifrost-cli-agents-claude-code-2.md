---
title: "Claude Code: Select a Bifrost project"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Claude Code: Select a Bifrost project."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-3.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Claude Code: Select a Bifrost project.

## Select a Bifrost project

With the CLI, select the project for this session:

```bash theme={null}
bifrost claude --project-id PROJECT_ID --model anthropic/claude-sonnet-4-6
# Or select by name:
bifrost claude --project-name customer-alpha
```

For direct Claude Code use, keep your gateway and user authentication configuration and add this to the repository's .claude/settings.json (shared) or .claude/settings.local.json (personal):

```json theme={null}
{
  "env": {
    "ANTHROPIC_CUSTOM_HEADERS": "x-bf-project-id: PROJECT_ID"
  }
}
```

Use one project header, either x-bf-project-id or x-bf-project-name. If other custom headers are needed, include them in the same string separated by \n; settings scopes replace this string rather than concatenate it. Never commit credentials. Start a new session after changing the selection, and verify the resolved project in Bifrost Logs. See [CLI project selection](https://docs.getbifrost.ai/quickstart/cli/coding-agents.md#attribute-requests-to-a-project) for supported harnesses and [Projects](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md) for membership and accounting.

These settings apply to local Claude Code. Anthropic-hosted cloud sessions do not apply gateway environment variables; see [Anthropic's gateway surface coverage](https://code.claude.com/docs/en/llm-gateway-connect#slack-cloud-sessions-and-remote-control).

## Static virtual key

Use this when a fixed virtual key is acceptable. Claude Code sends ANTHROPIC_AUTH_TOKEN as Authorization: Bearer <token>, which Bifrost accepts as a virtual key. No Anthropic account login is required.

1. Verify the key against Bifrost

```bash theme={null}
export ANTHROPIC_BASE_URL=https://bifrost.example.com/anthropic
export ANTHROPIC_AUTH_TOKEN=sk-bf-your-virtual-key

curl -sS -w '\n%{http_code}\n' "$ANTHROPIC_BASE_URL/v1/messages" \
  -H "Authorization: Bearer $ANTHROPIC_AUTH_TOKEN" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{"model": "claude-sonnet-4-6", "max_tokens": 16, "messages": [{"role": "user", "content": "ping"}]}'
```

A 200 with a JSON message confirms the URL, key, and model. A 401 means the key was rejected; a 403 usually means the key does not allow that provider or model.

2. Persist the configuration

Add an env block to your user settings, ~/.claude/settings.json (%USERPROFILE%\.claude\settings.json on Windows). Merge it into the existing file instead of replacing it.

```json theme={null}
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://bifrost.example.com/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "sk-bf-your-virtual-key"
  }
}
```

To scope the configuration to one repository, use .claude/settings.local.json and make sure it is gitignored.

3. Verify in Claude Code

Follow Verify requests reach Bifrost.

> [!WARNING]
>
> Never put a credential in a project's .claude/settings.json. That file is committed and shared with everyone who clones the repository.

## Use a Claude subscription through Bifrost

To keep billing on a Claude Pro, Max, Team, or Enterprise subscription while Bifrost applies governance and logging, sign in to Claude Code with /login and send the virtual key in a custom header instead of ANTHROPIC_AUTH_TOKEN:

```json theme={null}
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://bifrost.example.com/anthropic",
    "ANTHROPIC_CUSTOM_HEADERS": "x-bf-vk: sk-bf-your-virtual-key"
  }
}
```

Claude Code sends its subscription token as Authorization: Bearer sk-ant-oat…. On the /anthropic route, Bifrost forwards that token to Anthropic instead of selecting a provider key, and uses x-bf-vk for governance. Do not set ANTHROPIC_AUTH_TOKEN, ANTHROPIC_API_KEY, or apiKeyHelper in this mode; any of them replaces the subscription login. Subscription usage limits still apply.

## Dynamic credentials with apiKeyHelper

Claude Code's [apiKeyHelper](https://code.claude.com/docs/en/settings-reference#apikeyhelper) setting runs a command that prints the current credential. Use it whenever the credential expires, rotates, or comes from a vault or SSO tool.

> [!NOTE]
>
> The setting is named apiKeyHelper. Claude Code has no apiKeyScript setting.
