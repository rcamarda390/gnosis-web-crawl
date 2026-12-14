---
title: "Datasheet Editor: Editing an entry"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/datasheet-editor.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Datasheet Editor: Editing an entry."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-datasheet-editor.md
  - by-subject/bifrost/providers/bifrost-providers-datasheet-editor-3.md
---

# Datasheet Editor

> Source: https://docs.getbifrost.ai/providers/datasheet-editor.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Datasheet Editor: Editing an entry.

## Editing an entry

> [tab] Web UI
>
> 1. Navigate to Models → Datasheet Editor in the sidebar
> 2. Search for the model, or narrow the list by provider. Turn on Edited only to see the entries you have changed
> 3. Click the edit icon on the row
> 4. Change any field. Empty fields and Follow datasheet choices keep following upstream; the datasheet value is shown under each field
> 5. Click Save
>
> To undo a single field in the selected override, clear it (or use the reset icon next to a limit) and save. Reset to datasheet deletes the selected override. Other applicable overrides remain in effect; remove their edits too if you want to restore the upstream values.
>
> You can also open the editor from Model Catalog → Models: the model sheet links to its datasheet entry.

## Editing an entry (cont. 1)

> [tab] API
>
> Saving through the API requires a configured config store. Without one, the endpoint returns 503. For a file-only deployment without a config store, use the config.json tab instead.
>
> Save an override (creates it, or replaces the one saved for the same target):
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/models/datasheet/overrides \
>   -H "Content-Type: application/json" \
>   -d '{
>     "provider": "openai",
>     "model": "gpt-4o",
>     "mode": "chat",
>     "pricing_patch": {
>       "context_length": 64000,
>       "input_cost_per_token": 0.000002
>     },
>     "params_patch": {
>       "supports_response_schema": true
>     }
>   }'
> ```
>
> Saving re-records the upstream baseline, which also clears drift for that entry. A save with no patches removes a non-custom target's override. A custom save (is_custom: true) with no patches keeps the entry; if its model and mode are absent from the datasheet, its pricing fields are zero-valued. Use DELETE /api/models/datasheet/overrides/{id} to remove a custom entry. Unknown fields in the body are rejected with 400, so a misspelled patch name never reads as an empty save.
>
> List entries with upstream and effective values:
>
> ```bash theme={null}
> curl "http://localhost:8080/api/models/datasheet?query=gpt-4o&overridden_only=true"
> ```
>
> Read one entry, including the model-parameters entry before and after your edits:
>
> ```bash theme={null}
> curl "http://localhost:8080/api/models/datasheet/entry?provider=openai&model=gpt-4o&mode=chat"
> ```
>
> Delete an override:
>
> ```bash theme={null}
> curl -X DELETE http://localhost:8080/api/models/datasheet/overrides/{id}
> ```

## Editing an entry (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "datasheet_overrides": [
>     {
>       "provider": "openai",
>       "model": "gpt-4o",
>       "mode": "chat",
>       "pricing_patch": { "context_length": 64000 },
>       "params_patch": { "supports_response_schema": true }
>     },
>     {
>       "provider": "openai",
>       "model": "gpt-4o-mini",
>       "pricing_patch": { "is_deprecated": true }
>     }
>   ]
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | provider | string | Yes | Provider of the entry, e.g. openai |
> | model | string | Yes | Model name as it appears in the datasheet |
> | mode | string | No | Datasheet mode (chat, responses, embedding, ...). Omit to apply pricing_patch to every mode of the model. Required when is_custom is true |
> | is_custom | boolean | No | Adds an entry the datasheet does not list |
> | pricing_patch | object | No | Merge patch over the pricing entry |
> | params_patch | object | No | Merge patch over the model-parameters entry. provider cannot be patched |
>
> An entry from config.json is written only when it changes, so an edit you make to the same entry in the Web UI stands until the config.json entry itself changes. With "source_of_truth": "config.json" and a datasheet_overrides section present, overrides that are no longer listed in the file are removed at startup. An omitted section leaves stored overrides unchanged, and an explicit "datasheet_overrides": [] removes all of them.
