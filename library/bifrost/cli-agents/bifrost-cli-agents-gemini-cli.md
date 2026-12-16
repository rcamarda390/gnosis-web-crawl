---
title: "Gemini CLI"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/gemini-cli.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Gemini CLI."
relates_to:
---

# Gemini CLI

> Source: https://docs.getbifrost.ai/cli-agents/gemini-cli.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Gemini CLI.

> Use Gemini CLI with Bifrost's GenAI-compatible endpoint and a Bifrost virtual key.

[Gemini CLI](https://github.com/google-gemini/gemini-cli) is Google's terminal
coding agent. Bifrost exposes the GenAI-compatible endpoint it uses in API-key
mode.

## Install Gemini CLI

```bash theme={null}
npm install -g @google/gemini-cli
```

## Authentication requirement

> [!WARNING]
>
> Gemini CLI currently requires a Bifrost virtual key when gateway inference
> authentication is enabled. An Enterprise browser SSO session by itself is not
> enough for this harness.

Gemini CLI sends its API-key credential as x-goog-api-key. Bifrost Enterprise
agent sessions use Authorization: Bearer <agent-token>. Bifrost CLI therefore
does not pass an SSO agent token directly to Gemini, because it would travel in
the wrong credential field.

Google account OAuth, Google Cloud ADC, Vertex service accounts, and Bifrost
agent tokens are different authentication systems. Logging Gemini CLI into a
Google account does not authenticate the process to Bifrost.

## Recommended: launch with Bifrost CLI

```bash theme={null}
bifrost context add production \
  --base-url https://gateway.example.com \
  --use

printf '%s\n' "$BIFROST_VIRTUAL_KEY" |
  bifrost auth set-virtual-key --stdin

# Confirm the virtual key allows this model before launching
bifrost models list

bifrost run gemini --model gemini/gemini-2.5-pro
```

> [!NOTE]
>
> A new virtual key with no provider_configs denies all providers by default.
> Make sure gemini/gemini-2.5-pro (or the model you choose) appears in
> bifrost models list before launching, or the request is rejected.

If you are also signed in through bifrost auth login, keep the virtual key
configured for Gemini. Bifrost CLI uses the virtual key for this harness even
though Claude Code, Codex, and OpenCode can use the SSO agent token.

## Configure Gemini CLI manually

Select Use Gemini API Key in Gemini CLI and set:

```bash theme={null}
export GEMINI_API_KEY="your-bifrost-virtual-key"
export GOOGLE_GEMINI_BASE_URL="http://localhost:8080/genai"

gemini --model gemini/gemini-2.5-pro
```

For a remote gateway, use its HTTPS URL:

```bash theme={null}
export GOOGLE_GEMINI_BASE_URL="https://gateway.example.com/genai"
```

> [!NOTE]
>
> GOOGLE_GEMINI_BASE_URL applies to Gemini API-key authentication. The Google
> OAuth and Vertex AI modes have different transports and credentials and are not
> the supported route for authenticating to Bifrost's /genai endpoint.

## Use a non-Google model

Bifrost can translate GenAI requests to another configured provider. Supply the
full Bifrost model identifier:

```bash theme={null}
bifrost run gemini --model openai/gpt-5
bifrost run gemini --model anthropic/claude-sonnet-4-6
bifrost run gemini --model groq/llama-3.3-70b-versatile
```

The selected model must support the function calls and streaming behavior
Gemini CLI needs for file access, shell commands, and edits. A model being
listed by /v1/models does not guarantee full coding-agent compatibility.

## Troubleshooting

### Bifrost says Gemini cannot use Enterprise SSO directly

Configure a virtual key:

```bash theme={null}
printf '%s\n' "$BIFROST_VIRTUAL_KEY" |
  bifrost auth set-virtual-key --stdin
```

Then relaunch Gemini.

### Gemini asks for an API key

Confirm that GEMINI_API_KEY is present for a manual launch, or that
bifrost auth status reports has_virtual_key: true when launching through
Bifrost CLI.

### Requests go to Google instead of Bifrost

Select Use Gemini API Key, not Google account or Vertex authentication, and
verify GOOGLE_GEMINI_BASE_URL ends in /genai.

## Next steps

* [Bifrost CLI](by-subject/bifrost/quickstart/bifrost-quickstart-cli-getting-started.md)
* [Virtual keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md)
* [Provider configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md)
