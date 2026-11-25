---
title: "Aperture configuration reference: chat_models (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: chat_models (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-37.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-39.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: chat_models (cont. 1).

## chat_models (cont. 1)

| Field                   | Type    | Default               | Description                                                                                                                                                                                                                                      |
| ----------------------- | ------- | --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| model                 | string  | (required)            | Fully qualified provider/model glob pattern using the same syntax as grants.models (* matches any characters within a single path segment, ** matches zero or more segments).                                                            |
| display_name          | string  | ""                  | Label shown in the chat picker. When empty, falls back to the model's short ID (the part after the provider prefix).                                                                                                                             |
| priority              | integer | 0                   | Picker ordering priority. Higher values appear first. Ties are broken alphabetically by model ID. Also used as the tiebreaker for utility model selection.                                                                                       |
| title_gen             | boolean | false               | Flags this entry as eligible for conversation-title generation. The chat service selects the highest-priority title_gen entry whose model the user is granted. Falls back to the conversation's chosen model when nothing qualifies.           |

## chat_models (cont. 2)

| Field                   | Type    | Default               | Description                                                                                                                                                                                                                                      |
| ----------------------- | ------- | --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| summarize             | boolean | false               | Flags this entry as eligible for summarizing extended reasoning blocks in chat responses. Selection follows the same rules as title_gen. The title_gen and summarize roles are independent.                                                |
| hidden                | boolean | false               | Excludes matching models from the chat picker while keeping them eligible for the title_gen and summarize roles. Use it to reserve a model for background tasks without offering it for responses.                                           |
| context_window_tokens | integer | (model catalog value) | Overrides the context window Aperture assumes for chat. Must be a positive integer.                                                                                                                                                              |
| max_output_tokens     | integer | (model catalog value) | Maximum output tokens for chat responses. Aperture sends this value to the upstream provider, even for APIs where the limit is optional, and lowers it when the conversation leaves less room in the context window. Must be a positive integer. |
