---
title: "agentmemory README: Lessons"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Lessons."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-24.md
  - by-subject/agentmemory/general/agentmemory-readme-26.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Lessons.

## Lessons

Save a correction with memory_lesson_save. Saving the same lesson text reinforces the existing record. memory_lesson_recall ranks matches by text relevance, confidence and recency. Scheduled decay lowers confidence over time and can retire unreinforced lessons. Set LESSON_DECAY_ENABLED=false to disable the sweep.

## Actions

Create a work item with memory_action_create. Dependencies can leave it blocked until its prerequisites are done. Use memory_frontier to find available work, then memory_action_update to mark it active, record a result when done or mark it cancelled. For scheduled work with token permissions, use [workspace jobs](by-subject/agentmemory/docs/agentmemory-docs-workspaces.md).

## Crystals

A crystal summarizes finished actions into a narrative, outcomes, affected files and lessons. Pass comma-separated actionIds to memory_crystallize with a model provider configured. All selected actions must be done or cancelled. Check the linked source actions before relying on a summary.

## Viewer access

Open [the local viewer](http://localhost:3113) in a browser.

The viewer server binds to 127.0.0.1 by default and attaches the server secret when it forwards requests to the REST API. On a non-loopback bind, the HTML shell remains public but every proxy request requires the bearer; the viewer prompts for it and keeps it for the browser tab, or in the browser's local storage when Remember on this device is ticked (forget saved secret in the viewer footer removes it, and a rejected secret is removed automatically). Configure explicit host/origin allowlists and TLS before exposing a viewer. The REST-served /agentmemory/viewer endpoint follows the normal bearer-token rules and redirects browsers without a token to the viewer port. CSP headers use a per-response script nonce and disable inline handler attributes (script-src-attr 'none').

<h2 id="configuration"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-config.svg"><img src="assets/tags/section-config.svg" alt="Configuration" height="32" /></picture></h2>

## LLM Providers

agentmemory sends session content to an LLM only after you select a provider with AGENTMEMORY_LLM_PROVIDER, or turn on the Claude Agent SDK fallback with AGENTMEMORY_ALLOW_AGENT_SDK=true. A key that exists in your environment for another tool is never enough. A selected provider makes LLM-backed operations available (session summaries, consolidation, reflection), but it does not enable LLM-written observation compression on its own. That path also requires AGENTMEMORY_AUTO_COMPRESS=true.
