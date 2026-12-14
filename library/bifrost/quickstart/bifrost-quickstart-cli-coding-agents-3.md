---
title: "Coding agents: Persist configuration for direct use"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/cli/coding-agents.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Coding agents: Persist configuration for direct use."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-cli-coding-agents.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-cli-coding-agents-2.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-cli-coding-agents-4.md
---

# Coding agents

> Source: https://docs.getbifrost.ai/quickstart/cli/coding-agents.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Coding agents: Persist configuration for direct use.

## Persist configuration for direct use

bifrost configure writes the Bifrost endpoint, virtual key, and optional model into the harness's own configuration so it works when you run the harness directly. It supports all four agents and requires a virtual key: short-lived SSO tokens are never written to long-lived files.

```bash theme={null}
bifrost configure claude --model anthropic/claude-sonnet-4-6
bifrost configure codex --model openai/gpt-5
bifrost configure opencode --model openai/gpt-5
bifrost configure gemini --model gemini/gemini-2.5-pro
```

| Harness | Files changed |
| - | - |
| Claude Code | ~/.claude/settings.json: env.ANTHROPIC_BASE_URL, env.ANTHROPIC_AUTH_TOKEN, model settings; removes apiKeyHelper |
| Codex CLI | $CODEX_HOME/config.toml (defaults to ~/.codex/config.toml): custom bifrost provider and virtual key in experimental_bearer_token; preserves auth.json |
| OpenCode | ~/.config/opencode/opencode.json (honors XDG_CONFIG_HOME, OPENCODE_CONFIG, and existing .jsonc): bifrost provider, virtual key, and model |
| Gemini CLI | ~/.gemini/settings.json: API-key authentication and model; ~/.gemini/.env: virtual key, gateway URL, and model |

OpenCode requires --model on first configuration. Existing JSON settings are merged; comments and formatting may change, and unconfigure restores the original bytes. Environment variables and project settings can override these user settings. Gemini loads the first .env it finds, so a project .env can take precedence over the home configuration.

Before changing anything, the CLI saves a restoration receipt under ~/.bifrost/receipts/. To undo the change:

```bash theme={null}
bifrost unconfigure claude
bifrost unconfigure codex
bifrost unconfigure opencode
bifrost unconfigure gemini
```

## Persist configuration for direct use (cont. 1)

unconfigure restores the exact files captured before configuration. If you edited a configured file afterwards, configure and unconfigure refuse to overwrite it; rerun with --force to proceed. The receipt contains your original files and the virtual key, so it is written with owner-only permissions.

> [!WARNING]
>
> A persistent Claude Code configuration sets ANTHROPIC_AUTH_TOKEN, which outranks the SSO token helper used by bifrost claude. Run bifrost unconfigure claude before launching Claude Code with Enterprise SSO.

For Claude Code without the launcher and with SSO, configure apiKeyHelper yourself; see [Dynamic credentials with apiKeyHelper](by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md).

## Verify requests flow through Bifrost

1. Check the launch banner: endpoint shows your Bifrost URL and auth shows the expected credential type.
2. Inside the harness, confirm the model: /status in Claude Code and Codex, or the model footer in OpenCode.
3. Send a short prompt.
4. Confirm the request reached Bifrost:
   * Enterprise SSO users: bifrost usage shows updated budget usage and the model under top models for your identity.
   * Administrators: bifrost logs list --limit 5 or the dashboard Logs page shows the request with the expected virtual key or user.

## Harness caveats

* Model permissions. The launcher lists models from /v1/models using the effective credential, so it shows only models your user or virtual key can use. The model must also support the tool calling the harness relies on.
* Gemini CLI sends its credential as x-goog-api-key, which cannot carry an SSO session. Store a virtual key before launching Gemini on a gateway that enforces inference authentication.
* Codex CLI builds its /model picker from its own catalog. Start Codex with the full Bifrost model ID (bifrost codex --model provider/model) and confirm with /status. Codex uses the Responses API, so non-OpenAI models must support Responses tool calls through Bifrost.
* OpenCode shows the launched model as bifrost/<model>. Relaunch to switch to a model outside that generated provider. If colors differ from a direct launch, set an explicit theme in ~/.config/opencode/tui.json.
* Claude Code model setup, routing aliases, and MCP are covered in the [Claude Code guide](by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md).
