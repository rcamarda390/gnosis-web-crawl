---
title: "Playground: Session Management"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-repository/playground.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Playground: Session Management."
relates_to: ["bifrost-features-prompt-repository-playground", "bifrost-features-prompt-repository-playground-2"]
---

# Playground

> Source: https://docs.getbifrost.ai/features/prompt-repository/playground.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Playground: Session Management.

## Session Management

Sessions store the state of your prompt experiments.

Each prompt maintains its **own session history**, allowing you to explore different approaches without losing previous work.

With sessions you can:

* Save specific conversation states
* Rename sessions for clarity
* Switch between past experiments

<img src="https://mintcdn.com/bifrost/ET7tkxwvCxHtOs15/media/prompt-repo-sessions.png?fit=max&auto=format&n=ET7tkxwvCxHtOs15&q=85&s=7de8779a44a7ce33ef6471f97c245903" alt="Sessions" width="3024" height="1718" data-path="media/prompt-repo-sessions.png" />

***

## Using prompts in production

To attach committed versions to **Chat Completions** or **Responses** requests through the gateway (HTTP headers, merging, and caching behavior), see the [Prompts plugin](/features/prompt-repository/prompts-plugin).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
