---
title: "GitHub Copilot"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use GitHub Copilot."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-github-copilot-2.md
---

# GitHub Copilot

> Source: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use GitHub Copilot.

> Route requests to GitHub Copilot through Bifrost, billed to a Copilot seat

## Overview

GitHub Copilot serves OpenAI-shaped /chat/completions, /responses and /embeddings
endpoints, plus an Anthropic-shaped /v1/messages endpoint for Claude models. Bifrost picks
the endpoint per model, the same way it does for Azure. A few more things make Copilot unlike
other OpenAI-compatible providers, and all of them are handled for you:

* Seat billing - a key authenticates as one GitHub user, so usage bills to that user's Copilot seat (a personal plan, or a seat assigned by an organization).
* Per-account API host - the Copilot API host differs by plan tier, so Bifrost looks it up for the account rather than having you configure it.
* Editor identity - Copilot rejects requests that look like generic API clients. Bifrost sends the required headers on every call.
* Automatic token refresh - for sign-in and OAuth tokens, Bifrost exchanges the GitHub token for Copilot tokens (about thirty minutes each) and refreshes them before they expire. A personal access token is sent to Copilot directly.

> [!WARNING]
>
> The Copilot token exchange endpoint and the editor-identity headers are not part of any
> published GitHub API contract. They are derived from the behaviour of GitHub's own Copilot
> clients and can change without notice. The GitHub token layer underneath is documented and
> stable.

## Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | /chat/completions; /v1/messages for Claude models |
| Responses API | ✅ | ✅ | /responses; /v1/messages for Claude models; converted through /chat/completions for other models |
| Embeddings | ✅ | - | /embeddings |
| List Models | ✅ | - | /models |
| Text Completions | ❌ | ❌ | - |
| Image Generation | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Batch | ❌ | - | - |

> [!NOTE]
>
> Which models you can reach depends on your plan tier and your organization's Copilot
> policy. Two operators with valid credentials can see different catalogs, so check
> /v1/models rather than assuming a model is available.

## Before you start

You need a GitHub account with an active Copilot plan, or a Copilot seat assigned by an
organization. A key then authenticates in one of three ways:

| Way | Put in the key | Refreshed by Bifrost |
| - | - | - |
| Fine-grained personal access token | value: a github_pat_… token with the Copilot Requests account permission | Nothing to refresh: the PAT is sent as is and lasts as long as you set it to |
| Sign in with GitHub | value: the token the sign-in fills in | The Copilot token, yes. The GitHub token does not expire |
| Copilot API token | value: the token, plus network_config.base_url | No. It expires after about thirty minutes |

A GitHub OAuth token (gho_… or ghu_…) also works in value; Bifrost exchanges it for Copilot tokens and refreshes them.

> [!WARNING]
>
> Only github.com accounts are supported. Personal access tokens, sign-in tokens and OAuth tokens
> from GitHub Enterprise Cloud with data residency (*.ghe.com) or GitHub Enterprise Server are
> not accepted, because Bifrost looks up the Copilot plan and exchanges tokens on api.github.com.
