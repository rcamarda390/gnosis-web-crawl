---
title: "OpenCode"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/opencode.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use OpenCode."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-opencode-2.md
---

# OpenCode

> Source: https://docs.getbifrost.ai/cli-agents/opencode.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenCode.

> Use OpenCode with Bifrost through a generated provider, Enterprise SSO, or a virtual key.

[OpenCode](https://opencode.ai/) is a terminal coding agent that supports custom
providers. Bifrost CLI generates an isolated OpenCode provider for the selected
gateway model.

> [!TIP]
>
> OpenCode sends x-session-affinity and x-session-id on every request, so a
> session sticks to the provider and key that served it and keeps hitting the same
> prompt cache, with nothing to configure. See
> [Session Affinity](by-subject/bifrost/providers/bifrost-providers-session-affinity.md).

## Recommended: launch with Bifrost CLI

```bash theme={null}
bifrost context add production \
  --base-url https://gateway.example.com \
  --use

# Enterprise user-scoped inference
bifrost auth login

# Or configure a virtual key
printf '%s\n' "$BIFROST_VIRTUAL_KEY" |
  bifrost auth set-virtual-key --stdin

bifrost run opencode --model openai/gpt-5
```

Bifrost creates a temporary OpenCode runtime configuration with:

* a provider named bifrost;
* the Bifrost /openai endpoint;
* the selected provider-qualified model; and
* the effective SSO agent token or virtual key.

OpenCode sees the selected model as bifrost/<provider>/<model>, for example
bifrost/openai/gpt-5. The temporary configuration is removed when the process
exits.

Enterprise SSO and virtual keys are both supported.

> [!WARNING]
>
> OpenCode receives one agent access token when it starts. If a long-running
> session reaches token expiry, exit and relaunch it through Bifrost so the CLI
> can refresh the Enterprise session first.

## Configure OpenCode manually with a virtual key

Create or update ~/.config/opencode/opencode.json:

```jsonc theme={null}
{
  "$schema": "https://opencode.ai/config.json",
  "model": "bifrost/openai/gpt-5",
  "provider": {
    "bifrost": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "Bifrost",
      "options": {
        "baseURL": "http://localhost:8080/openai",
        "apiKey": "your-bifrost-virtual-key"
      },
      "models": {
        "openai/gpt-5": {},
        "anthropic/claude-sonnet-4-6": {},
        "gemini/gemini-2.5-pro": {}
      }
    }
  }
}
```

Use the provider/model pair as OpenCode's model reference:

```text theme={null}
bifrost/openai/gpt-5
bifrost/anthropic/claude-sonnet-4-6
bifrost/gemini/gemini-2.5-pro
```

When configuring multiple teams or environments, use a separate Bifrost virtual
key for each required governance boundary.

## Model selection

Bifrost's generated OpenCode provider contains the model selected when the
harness starts. Relaunch from the Bifrost chooser or command line to use a model
that is not in that generated provider:

```bash theme={null}
bifrost run opencode --model anthropic/claude-sonnet-4-6
```

The target must support the tool calls and streaming behavior OpenCode uses for
file access, terminal commands, and editing.

## Theme and terminal appearance

The OpenCode conversation, prompt boxes, activity lines, and model footer are
rendered by OpenCode. Harnesses selected through bifrost launch receive native
terminal passthrough, matching the rendering used by bifrost opencode.
The optional bifrost launch --tabs mode uses Bifrost's virtual terminal and
may render modern terminal features differently.

Bifrost currently checks ~/.config/opencode/tui.json. If that file has no
explicit theme, Bifrost supplies a temporary OpenCode TUI configuration with:

```json theme={null}
{
  "theme": "system"
}
```

OpenCode's system theme uses the terminal ANSI palette and background. It can
therefore have low contrast on some terminal palettes even though Bifrost does
not reinterpret the harness output.

To keep the normal OpenCode appearance, create
~/.config/opencode/tui.json:

```json theme={null}
{
  "$schema": "https://opencode.ai/tui.json",
  "theme": "opencode"
}
```

You can replace opencode with another built-in or custom OpenCode theme. Use
tui.json for the launcher-detected global setting; TUI options are separate
from the provider settings in opencode.json.
