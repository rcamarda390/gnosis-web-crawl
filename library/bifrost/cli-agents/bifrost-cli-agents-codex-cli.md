---
title: "Codex CLI"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/codex-cli.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Codex CLI."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli-2.md
---

# Codex CLI

> Source: https://docs.getbifrost.ai/cli-agents/codex-cli.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Codex CLI.

> Use Codex CLI with Bifrost through a custom Responses API provider.

[Codex CLI](https://developers.openai.com/codex/cli/) is OpenAI's terminal
coding agent. Bifrost connects it through a named custom provider backed by the
OpenAI-compatible Responses API.

> [!TIP]
>
> Codex CLI sends a session-id header on every request, so a session sticks to
> the provider and key that served it and keeps hitting the same prompt cache,
> with nothing to configure. See [Session Affinity](https://docs.getbifrost.ai/providers/session-affinity.md).

## Install Codex CLI

```bash theme={null}
npm install -g @openai/codex
```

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

# Confirm the virtual key allows this model before launching
bifrost models list

bifrost run codex --model openai/gpt-5
```

> [!NOTE]
>
> A new virtual key with no provider_configs denies all providers by default.
> Make sure openai/gpt-5 (or the model you choose) appears in
> bifrost models list before launching, or the request is rejected.

Bifrost creates an isolated temporary CODEX_HOME for the launched process and
declares a bifrost model provider. It copies the user's config.toml first,
preserving MCP servers, project trust entries, reasoning preferences, and other
non-auth settings before replacing the model-provider routing. The user's
normal authentication and session history remain isolated, and changes Codex
makes inside the temporary home are discarded when the process exits.

Enterprise SSO and virtual keys are both supported. With SSO, Codex receives
the current Bifrost agent access token only in its child-process environment.
The token is not written to the temporary Codex provider configuration.

> [!WARNING]
>
> Codex currently receives one agent access token when the process starts. If a
> long-running Codex session reaches token expiry, exit and relaunch it through
> Bifrost so the CLI can refresh the Enterprise session first.

## Persist a virtual key for direct Codex launches

```bash theme={null}
bifrost configure codex --model openai/gpt-5
codex
# Restore the original configuration when finished:
bifrost unconfigure codex
```

This writes the current context's Bifrost virtual key as experimental_bearer_token
on the bifrost provider in $CODEX_HOME/config.toml (default
~/.codex/config.toml). It preserves your OpenAI/ChatGPT login in auth.json.
A virtual key is required; Enterprise SSO tokens are not persisted. See
[Persistent coding-agent configuration](https://docs.getbifrost.ai/quickstart/cli/coding-agents.md#persist-configuration-for-direct-use).

## Configure Codex manually with a virtual key

> [!NOTE]
>
> An existing ChatGPT or OpenAI login does not need /logout. With
> requires_openai_auth = false, Codex authenticates the bifrost provider with
> its own key (env_key here, or experimental_bearer_token when written by
> bifrost configure codex) and leaves the login in auth.json for other providers.

Export the virtual key in the same terminal used to start Codex:

```bash theme={null}
export OPENAI_API_KEY="your-bifrost-virtual-key"
```

Add a named provider to ~/.codex/config.toml:

```toml theme={null}
model = "openai/gpt-5"
model_provider = "bifrost"

[model_providers.bifrost]
name = "Bifrost"
base_url = "http://localhost:8080/openai/v1"
wire_api = "responses"
env_key = "OPENAI_API_KEY"
requires_openai_auth = false
supports_websockets = false
```

The trailing /v1 is required because Codex appends /responses to the custom
provider URL. supports_websockets = false keeps the custom provider on
HTTP(S) Responses requests, which is required when Bifrost translates the
request to a provider that does not implement OpenAI's stateful Responses
WebSocket protocol.

> [!WARNING]
>
> Use a named model_providers entry. Setting only OPENAI_BASE_URL or
> OPENAI_API_KEY can leave Codex on its built-in OpenAI provider, where OpenAI
> OAuth and built-in transport behavior can take precedence.
