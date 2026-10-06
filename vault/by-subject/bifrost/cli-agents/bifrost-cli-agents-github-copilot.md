---
title: "GitHub Copilot"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/github-copilot.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use GitHub Copilot."
relates_to: ["bifrost-cli-agents-github-copilot-2"]
---

# GitHub Copilot

> Source: https://docs.getbifrost.ai/cli-agents/github-copilot.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitHub Copilot.

> Route GitHub Copilot App, Copilot CLI, and the VS Code Copilot Chat extension through Bifrost using each surface's Bring Your Own Key (BYOK) support.

GitHub Copilot ships **Bring Your Own Key (BYOK)** support across all three of its surfaces - the standalone [Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app), [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli), and the [Copilot Chat extension for VS Code](https://code.visualstudio.com/docs/agent-customization/language-models).

<Note>
  If your Allowed Headers are already set to `*`, you can skip this note. If not and you face issues integrating Bifrost with Copilot, try switching to `*` or adding the specific headers required by your client. By default, Bifrost whitelists: `Content-Type`, `Authorization`, `X-Requested-With`, `X-Stainless-Timeout`, and `X-Api-Key`.
</Note>

<Note>
  BYOK is a recent addition to all three surfaces and menu labels can shift between releases. If a step below doesn't match what you see, update to the latest version of the app/CLI/extension first.
</Note>

## GitHub Copilot App

The [GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app) is the standalone desktop client for running agentic coding sessions outside an editor. It supports BYOK, so you can run sessions entirely against Bifrost - you still sign in with a GitHub account, but you don't need an active Copilot plan if you're only using your own provider.

1. Open the Copilot app and go to **Settings → Model Providers → Add Provider**.

2. Choose the **OpenAI-compatible** provider type (Anthropic is also listed if you'd rather point at Bifrost's native Anthropic surface - see the alternative below).

3. Fill in the provider details:

   | Field | Value |
   | - | - |
   | **Name** | `Bifrost` (or anything you'll recognize in the model picker) |
   | **Base URL** | `http://localhost:8080/openai/v1/chat/completions` (or your deployed Bifrost host, e.g. `https://bifrost.example.com/openai/v1/chat/completions`) |
   | **API Key** | Your Bifrost virtual key |

4. Save. Bifrost-routed models now appear in the app's model picker alongside any GitHub-hosted models, and you choose which one to use per session.

<Note>
  To use Bifrost's native Anthropic-compatible surface instead, add an **Anthropic** provider with base URL `http://localhost:8080/anthropic` and your Bifrost virtual key as the API key.
</Note>

Provider credentials are stored in your OS's credential store and are never displayed back in the UI.
