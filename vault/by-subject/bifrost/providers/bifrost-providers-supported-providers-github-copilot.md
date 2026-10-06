---
title: "GitHub Copilot"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use GitHub Copilot."
relates_to: ["bifrost-providers-supported-providers-github-copilot-2"]
---

# GitHub Copilot

> Source: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitHub Copilot.

> Route requests to GitHub Copilot through Bifrost, billed to your organization

## Overview

GitHub Copilot is an **OpenAI-compatible provider** with a dedicated Bifrost provider
implementation. Two things make it unlike the other OpenAI-compatible providers, and both
are handled for you:

* **Organization billing** - Bifrost authenticates as a GitHub App, so Copilot usage bills to the organization that owns the App installation. No individual Copilot seat is consumed.
* **Per-account API host** - the Copilot API host differs by plan tier and arrives with the token, so it is resolved per request rather than configured.
* **Editor identity** - Copilot rejects requests that look like generic API clients. Bifrost sends the required headers on every call.
* **Automatic token refresh** - GitHub App installation tokens live one hour and Copilot tokens about thirty minutes. Bifrost mints and refreshes both.

<Warning>
  The Copilot token exchange endpoint and the editor-identity headers are not part of any
  published GitHub API contract. They are derived from the behaviour of GitHub's own Copilot
  clients and can change without notice. The OAuth and GitHub App layers underneath are
  documented and stable.
</Warning>

### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint |
| - | - | - | - |
| Chat Completions | ✅ | ✅ | `/chat/completions` |
| Responses API | ✅ | ✅ | converted through `/chat/completions` |
| List Models | ✅ | - | `/models` |
| Text Completions | ❌ | ❌ | - |
| Embeddings | ❌ | - | - |
| Image Generation | ❌ | ❌ | - |
| Speech (TTS) | ❌ | ❌ | - |
| Transcriptions (STT) | ❌ | ❌ | - |
| Batch | ❌ | - | - |

<Note>
  Which models you can reach depends on your plan tier and your organization's Copilot
  policy. Two operators with valid credentials can see different catalogs, so check
  `/v1/models` rather than assuming a model is available.
</Note>

***

## Before you start

Server-to-server access needs three things set up on the GitHub side. All three are
prerequisites, not optional hardening.

1. Create a **GitHub App** with the **Copilot Requests** repository permission set to **Read & write**.
2. Install it on the **organization that should be billed**. The Copilot permission check currently requires **All repositories** access.
3. Enable the organization for **Copilot requests from GitHub App installations**.

Then collect four values:

| Value | Form |
| - | - |
| App ID **or** Client ID | Either works as the JWT issuer; GitHub recommends the Client ID, which looks like `Iv1.b507a08c87ecfe98` |
| Installation ID | Digits only |
| Repository ID | Digits only |
| Private key | A PKCS#1 (`BEGIN RSA PRIVATE KEY`) or PKCS#8 (`BEGIN PRIVATE KEY`) PEM block |

Bifrost validates these shapes when you save the key, so a typo is caught in the form rather
than at the first request. Values supplied as `env.` or vault references are checked when
they resolve, not at save time.

<Note>
  The **Allow use of Copilot CLI billed to the organization** policy is not part of this flow.
  It applies to running Copilot CLI in GitHub Actions with the built-in `GITHUB_TOKEN`, which
  is a different path from the GitHub App credentials described here.
</Note>

<Note>
  A repository ID is needed even though step 2 already grants All repositories access.
  Copilot's permission check looks for one in the token request, so it is a required part of
  the request shape rather than a scoping choice. Any repository the installation can see
  works.
</Note>

***
