---
title: "Claude Code: Troubleshooting"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Claude Code: Troubleshooting."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-7.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-9.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Claude Code: Troubleshooting.

## Troubleshooting

| Symptom | Cause | Fix |
| - | - | - |
| Claude Code opens the login screen | No Bifrost credential reached the session, or it is in a project settings file that applies only after the trust prompt | Set the credential in ~/.claude/settings.json or your shell, then restart claude |
| 401 errors | The credential is invalid, expired, revoked, or not a Bifrost credential | Re-run the curl test. For SSO, run bifrost auth login |
| Your apiKeyHelper script is failing | The helper exited non-zero, timed out, or printed nothing | Run the helper command directly in a terminal. For Bifrost CLI, run bifrost auth status --output json |
| Requests are attributed to the wrong identity | ANTHROPIC_AUTH_TOKEN or ANTHROPIC_API_KEY outranks apiKeyHelper | Remove them from settings and your shell, then confirm with /status |
| 403 or model-not-allowed errors | The virtual key or access profile does not allow the provider or model | Check the key's provider configuration, or run bifrost models list with the same credential |
| Startup warning naming two credential sources | A gateway credential and a saved claude.ai login are both present | Run /logout to keep only the Bifrost credential |
| 400 naming context_management or Extra inputs are not permitted | The upstream provider behind Bifrost rejects pre-release Claude fields | Set CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1 |

## Model configuration

> [!TIP]
>
> Claude Code sends x-claude-code-session-id on every request, so a session sticks to the provider and key that served it and keeps hitting the same prompt cache, with nothing to configure. See [Session Affinity](by-subject/bifrost/providers/bifrost-providers-session-affinity.md).

> [!TIP]
>
> When a [model router](by-subject/bifrost/features/bifrost-features-routers.md) classifies Claude Code's requests, set CLAUDE_CODE_GATEWAY_HINT_HEADERS=1 in the same env block. Claude Code then labels each request with x-claude-code-request-class, and the router keeps side requests (compaction, titles, suggestions, auto mode classifier checks) from changing the conversation's tier. See [Claude Code side requests](by-subject/bifrost/features/bifrost-features-routers.md).

Claude Code maps its sonnet, opus, and haiku aliases through ANTHROPIC_DEFAULT_SONNET_MODEL, ANTHROPIC_DEFAULT_OPUS_MODEL, and ANTHROPIC_DEFAULT_HAIKU_MODEL. ANTHROPIC_MODEL or --model selects the session model. A model value in settings that names a specific model ID overrides the alias mapping for new sessions, so remove it or set it to an alias when you manage models through these variables.

The env snippets below show only the model variables. Add them to the same env block as your base URL and credential.

## Using alias

This approach uses Bifrost's [dynamic aliasing via routing rules](by-subject/bifrost/providers/bifrost-providers-aliasing-models.md). The names sonnet-model and haiku-model are arbitrary labels that Claude Code sends, and a routing rule rewrites them to whatever provider and model you want at request time. Because the rewrite is rule-based, you can route the same alias to different targets per scope, per header, or per other request attributes.

1. Add these routing rules in Bifrost.

sonnet-model route

* Keep it at the global level and assign the priority you want.
* Add a model condition model = sonnet-model. This option is not available out of the box, so type the string and select Create sonnet-model.
* Add a second header condition that checks whether user-agent starts with claude-cli.
* Map the model to any model configured in Bifrost, from Anthropic, OpenAI, Gemini, or another provider. The example uses vertex/claude-sonnet-4-6.

sonnet-model routing example

haiku-model route

* Repeat the steps above, replacing sonnet-model with haiku-model.

2. Set the aliases in Claude Code:

```json theme={null}
"env": {
  "ANTHROPIC_DEFAULT_HAIKU_MODEL": "haiku-model",
  "ANTHROPIC_DEFAULT_SONNET_MODEL": "sonnet-model"
}
```

An arbitrary alias such as sonnet-model may not be recognized by Claude Code for features that depend on the model name. See Auto mode classifier compatibility.
