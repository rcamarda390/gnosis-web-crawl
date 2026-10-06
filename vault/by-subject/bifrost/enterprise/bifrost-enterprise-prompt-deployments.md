---
title: "Prompt Deployments"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/prompt-deployments.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prompt Deployments."
relates_to: ["bifrost-enterprise-prompt-deployments-2"]
---

# Prompt Deployments

> Source: https://docs.getbifrost.ai/enterprise/prompt-deployments.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prompt Deployments.

> Enterprise version routing for the Prompt Repository: CEL matching rules and weighted traffic distribution decide which committed prompt version serves each request.

## Overview

A **prompt deployment** is a rule attached to a single prompt in the [Prompt Repository](/features/prompt-repository/playground) that decides **which committed version** of that prompt serves a request. Each deployment pairs a **matching rule** (a CEL expression over request attributes) with a **traffic distribution** (a weighted split across version numbers).

This lets you ship a prompt change without changing any client code: callers keep sending the same prompt ID, and the gateway picks the version.

**What it enables:**

* **A/B testing** - split traffic 50/50 (or any ratio) across two committed versions and compare them in logs.
* **Staged rollout** - start a new version at 10%, widen as it proves out.
* **Conditional versions** - serve a different version per model, per provider, per request type, or per request header.

<Info>
  Prompt deployments are part of the Bifrost **enterprise** license. Open-source Bifrost ships the Prompt Repository and the [prompts plugin](/features/prompt-repository/prompts-plugin), where the caller picks the version explicitly with the `x-bf-prompt-version` header. Server-side version selection is what enterprise adds.
</Info>

***

## How it works

Deployments do not change how a prompt is selected - the request still names the prompt with the `x-bf-prompt-id` header. They only change **which version** of that prompt is injected.

```mermaid theme={null}
flowchart TB
    Client([Client sends x-bf-prompt-id]) --> PreHook["HTTP pre-hook:<br/>capture headers and query params"]
    PreHook --> Match{"Evaluate this prompt's<br/>deployments, newest first"}
    Match -->|First CEL match| Split["Weighted random pick from<br/>traffic_distribution"]
    Match -->|No match| Fallback["x-bf-prompt-version header,<br/>else latest version"]
    Split --> Inject["Prepend that version's messages<br/>and merge its model params"]
    Fallback --> Inject
    Inject --> Provider[Provider]
```

Resolution, in order:

1. **No `x-bf-prompt-id` header** - the plugin does nothing and the request passes through untouched.
2. **Deployments for that prompt are evaluated newest-first** (by creation time, descending). A deployment with an empty traffic distribution is skipped entirely.
3. **The first deployment whose CEL expression matches wins.** Evaluation stops there - later deployments are not consulted.
4. **A version is drawn from that deployment's traffic distribution** by weighted random selection. Entries at `0%` are never drawn.
5. **If no deployment matches**, the plugin falls back to the `x-bf-prompt-version` header, and if that is absent, to the prompt's latest committed version.

<Note>
  A matching deployment **overrides** the `x-bf-prompt-version` header. The header is only honoured when no deployment matches the request.
</Note>

***

## Prerequisites

* An enterprise Bifrost deployment with a **config store that holds the Prompt Repository tables** (typically PostgreSQL).
* A prompt with **at least two committed versions** - deployments route between version numbers, so there is nothing to split until you have committed more than one.
* The `enterprise-prompts` plugin, which is initialized automatically by the enterprise gateway. There is no `config.json` section for deployments; they are stored in the database and managed through the UI or the API.

***
