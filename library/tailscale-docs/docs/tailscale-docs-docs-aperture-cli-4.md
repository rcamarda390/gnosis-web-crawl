---
title: "Aperture CLI: Gemini CLI"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture CLI: Gemini CLI."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-5.md
---

# Aperture CLI

> Source: https://tailscale.com/docs/aperture/cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture CLI: Gemini CLI.

## Gemini CLI

[Gemini CLI][xt-gemini-cli] is Google's terminal coding agent for Gemini models. It uses native Google APIs, not OpenAI Chat Completions.

* Binary: gemini
* Provider types: [Google Vertex][docs-use-geap], [Gemini API][docs-use-google-gemini]
* Install: npm install -g @google/gemini-cli
* Full-auto flag: --yolo

Gemini CLI 0.40 or later requires a custom gateway URL to use HTTPS and a fully qualified domain name. Use your Aperture gateway's full tailnet name, such as https://<aperture-hostname>.<tailnet-name>.ts.net, rather than a short name such as http://ai or https://ai. Set the URL in Settings > Aperture Endpoints before launch. The Aperture CLI checks these requirements before starting Gemini CLI.

The Aperture CLI sets the following environment variables based on the selected provider type:

| Provider type | Environment variables                                         |
| ------------- | ------------------------------------------------------------- |
| Google Vertex | GOOGLE_VERTEX_BASE_URL, GOOGLE_API_KEY                    |
| Gemini API    | GEMINI_API_KEY, GEMINI_BASE_URL, GOOGLE_GEMINI_BASE_URL |

For the Gemini API provider type, the Aperture CLI sets both GEMINI_BASE_URL and GOOGLE_GEMINI_BASE_URL for compatibility across Gemini CLI versions. Gemini CLI 0.40 or later reads GOOGLE_GEMINI_BASE_URL. Earlier versions use GEMINI_BASE_URL.

For the selected back end, the Aperture CLI sets GOOGLE_API_KEY or GEMINI_API_KEY to "not-needed". These values are placeholders rather than upstream provider credentials. Aperture handles upstream authentication.

The Aperture CLI also sets GEMINI_CLI_HOME to point to its managed configuration directory.

The Aperture CLI writes a persistent settings file at <config-dir>/aperture/gemini-home/.gemini/settings.json with the authentication type for the selected provider type. This file persists between sessions. Refer to [persistent state][ar-persistent-state] for <config-dir> values by operating system.

## GitHub Copilot

[GitHub Copilot CLI][xt-github-copilot] is GitHub's terminal coding agent.

* Binary: copilot
* Provider types: [OpenAI Compatible][docs-use-openai-compatible-provider], [Anthropic API][docs-use-anthropic]
* Install: npm install -g @github/copilot

The Aperture CLI sets the following environment variables based on the selected back end:

| Back end                | Environment variables                                                                                                                                                                                              |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| OpenAI Chat Completions | COPILOT_PROVIDER_TYPE=openai, COPILOT_PROVIDER_API_KEY, COPILOT_OFFLINE, COPILOT_PROVIDER_BASE_URL (with /v1 suffix), COPILOT_PROVIDER_WIRE_API=completions, COPILOT_MODEL (when you select a model) |
| OpenAI Responses        | COPILOT_PROVIDER_TYPE=openai, COPILOT_PROVIDER_API_KEY, COPILOT_OFFLINE, COPILOT_PROVIDER_BASE_URL (with /v1 suffix), COPILOT_PROVIDER_WIRE_API=responses, COPILOT_MODEL (when you select a model)   |
| Anthropic Messages      | COPILOT_PROVIDER_TYPE=anthropic, COPILOT_PROVIDER_API_KEY, COPILOT_OFFLINE, COPILOT_PROVIDER_BASE_URL (no /v1 suffix), COPILOT_MODEL (when you select a model)                                         |

GitHub Copilot supports two provider types (OpenAI Compatible and Anthropic API) with three back-end variants. The OpenAI Compatible provider type offers two wire-API modes: Chat Completions and Responses. The Aperture CLI presents all three back ends as options when a provider supports them.

The Aperture CLI does not pass a full-auto mode flag to GitHub Copilot.
