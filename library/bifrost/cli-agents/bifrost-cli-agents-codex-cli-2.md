---
title: "Codex CLI: Sign in with ChatGPT through Bifrost"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/codex-cli.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Codex CLI: Sign in with ChatGPT through Bifrost."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli-3.md
---

# Codex CLI

> Source: https://docs.getbifrost.ai/cli-agents/codex-cli.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Codex CLI: Sign in with ChatGPT through Bifrost.

## Sign in with ChatGPT through Bifrost

Teams on a ChatGPT workspace can keep Codex signed in with ChatGPT
and still send every model request through Bifrost. Codex keeps the ChatGPT
token in Authorization, and the Bifrost virtual key travels in x-bf-vk.
Bifrost checks the virtual key, drops it, and forwards the request to the
ChatGPT Codex backend with the ChatGPT headers unchanged. The ChatGPT seat pays
for the tokens. This follows OpenAI's
[Sign in with ChatGPT through a gateway](https://learn.chatgpt.com/docs/enterprise/sign-in-with-chatgpt-through-a-gateway)
guide, using its header option. It works the same way in the Codex CLI and in
Codex inside the ChatGPT desktop app, since both read the same Codex
configuration.

Add the provider to your workspace's cloud-managed requirements.toml in
ChatGPT's [managed configuration](https://learn.chatgpt.com/docs/enterprise/managed-configuration),
or to ~/.codex/config.toml to try it on one machine:

```toml theme={null}
model_provider = "bifrost"

[model_providers.bifrost]
name = "Bifrost"
base_url = "https://gateway.example.com/chatgpt_passthrough/backend-api/codex"
wire_api = "responses"
requires_openai_auth = true
supports_websockets = true
env_http_headers = { "x-bf-vk" = "BIFROST_VIRTUAL_KEY" }
```

Export the virtual key in the environment Codex starts from, then sign in with
ChatGPT inside Codex:

```bash theme={null}
export BIFROST_VIRTUAL_KEY="sk-bf-..."
unset OPENAI_API_KEY
codex
```

Bifrost forwards two routes under this base URL: GET /models for the Codex
model picker and /responses for each turn. Bifrost refuses every other path
and method.

## Sign in with ChatGPT through Bifrost (cont. 1)

With supports_websockets = true, Codex opens one WebSocket to /responses per
session and sends each turn over it, so later turns carry only the new input.
Bifrost relays that socket to ChatGPT frame by frame and runs every turn
through the virtual key's checks, logging and billing, the same way it does for a
turn sent over HTTP. If Bifrost refuses the upgrade, for example because the
request carries no ChatGPT token, Codex switches to HTTP for the rest of the
session on its own. Set supports_websockets = false to always use HTTP.

Bifrost closes a socket that has no response in progress and no traffic for 15
minutes, and Codex opens a new one for its next turn. Each caller can hold up
to 32 of these sockets at once.

> [!NOTE]
>
> Model names are the ones your ChatGPT plan offers, such as gpt-5.5, without
> a provider prefix. Requests go straight to ChatGPT, so Bifrost routing,
> fallbacks, and non-OpenAI models do not apply on this path. Use the
> virtual key setup for those.

The virtual key's governance still applies. Bifrost checks each turn's model
against the key's allowed models, and budgets and rate limits count the usage
ChatGPT reports. The model list Codex fetches for its /model picker is
trimmed to the OpenAI models the key allows, so a key limited to gpt-5.5
shows only gpt-5.5. Codex caches that list, so a change to the key's allowed
models reaches the picker on the next refresh. Without a Bifrost credential the
list comes back as ChatGPT sent it.

The ChatGPT token stands in for a Bifrost provider key, so no OpenAI key is
picked for these requests. Provider-key limits, key weights, and the key column
in logs do not apply to them. Bifrost forwards only tokens that
ChatGPT issued. Any other Authorization value on this route, such as an
OpenAI API key or a token from your identity provider, never reaches ChatGPT,
and Bifrost sends its stored OpenAI key in its place.

## Sign in with ChatGPT through Bifrost (cont. 2)

> [!WARNING]
>
> Codex reads BIFROST_VIRTUAL_KEY once at launch and never refreshes it. After
> you rotate the virtual key, restart Codex. The desktop app needs the variable
> set on the app process itself.
