---
title: "Aperture configuration reference: database (cont. 11)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: database (cont. 11)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-36.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-38.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: database (cont. 11).

## database (cont. 11)

Aperture indexes the header for new requests immediately. Aperture backfills older requests from captures that remain within the retention window. It cannot backfill requests whose captures have already been purged.

> Note:
>
> The backfill process finishes all historical data, but might not immediately reindex the current calendar day. It fills in missed entries for the current day when the next day begins.

Aperture redacts detected credentials in stored header values. Built-in checks cover common formats, including bearer tokens, JWTs, and API keys with prefixes such as sk-, AKIA, ghp_, and xoxb-, plus high-entropy values. Matching values are stored as (redacted). These checks are fixed and cannot detect every secret. To make sure Aperture never stores a header's value, set redact_values on that header.

```json
"headers": {
  "filterable": [
    { "name": "x-request-id" },
    { "name": "user-agent" },
    { "name": "authorization", "redact_values": true },
  ],
},
```

> Note:
>
> For step-by-step guidance, refer to [Filter logs by header][docs-aperture-filter-logs-by-header].

## chat_models

The chat_models section controls which models appear in the Aperture chat UI picker, their display names and order, and their utility roles for title generation and summarization.

This section does not grant access. When chat_models has entries, a model must match both a grant and a chat_models entry to appear in the picker. When the section is omitted or empty, the picker shows all granted models whose provider declares a chat-compatible API, labeled with their raw model IDs.

Use provider/model IDs or patterns in chat_models, not [model alias][docs-aperture-model-aliases] names. The display_name field changes the picker label. It does not create an alias for API requests.

> Note:
>
> The web portal is available by default. Set enable_portal to false in a [grant][ar-grant-capability-fields] to disable it for matched non-admin users. An explicit true wins over a broader opt-out, and admins always retain access. The legacy enable_chat_ui field has the same effect for existing configurations. The chat_models section controls what the chat model picker shows, not who can access the portal.

```json
{
  "chat_models": [
    {"model": "anthropic/claude-opus-5-5", "display_name": "Claude Opus", "priority": 100},
    {"model": "anthropic/claude-sonnet-5-5", "display_name": "Claude Sonnet", "priority": 90},
    {"model": "anthropic/claude-haiku-4-5-20251001", "display_name": "Claude Haiku", "priority": 70,
     "title_gen": true, "summarize": true},
    {"model": "openai/gpt-5*", "priority": 50}
  ]
}
```

#### chat_models fields

Each entry in the chat_models array accepts the following fields:
