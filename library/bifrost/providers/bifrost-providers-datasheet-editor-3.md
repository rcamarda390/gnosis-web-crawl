---
title: "Datasheet Editor: Adding a custom model"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/datasheet-editor.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Datasheet Editor: Adding a custom model."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-datasheet-editor.md
  - by-subject/bifrost/providers/bifrost-providers-datasheet-editor-2.md
---

# Datasheet Editor

> Source: https://docs.getbifrost.ai/providers/datasheet-editor.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Datasheet Editor: Adding a custom model.

## Adding a custom model

A custom entry describes a model the datasheet does not list. Bifrost prices requests to it from your values and reports its limits and capabilities like any other model. If the datasheet later starts listing the same model, your values still win, and the upstream values show up next to them.

> [tab] Web UI
>
> 1. Navigate to Models → Datasheet Editor
> 2. Click Add custom model
> 3. Pick the provider, enter the model name and choose the mode
> 4. Fill in the limits, prices and capabilities you need
> 5. Click Save

> [tab] API
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/models/datasheet/overrides \
>   -H "Content-Type: application/json" \
>   -d '{
>     "provider": "openai",
>     "model": "ft:gpt-4o-mini:acme:support",
>     "mode": "chat",
>     "is_custom": true,
>     "pricing_patch": {
>       "context_length": 128000,
>       "max_output_tokens": 16384,
>       "input_cost_per_token": 0.0000003,
>       "output_cost_per_token": 0.0000012
>     },
>     "params_patch": {
>       "max_output_tokens": 16384,
>       "supports_function_calling": true
>     }
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "datasheet_overrides": [
>     {
>       "provider": "openai",
>       "model": "ft:gpt-4o-mini:acme:support",
>       "mode": "chat",
>       "is_custom": true,
>       "pricing_patch": {
>         "input_cost_per_token": 0.0000003,
>         "output_cost_per_token": 0.0000012
>       }
>     }
>   ]
> }
> ```

## Upstream drift

With a config store, saving an override records the upstream value of every field it patches. After each sync Bifrost compares those baselines with the current upstream values:

* In the Web UI the entry gets an Upstream changed badge, and the field shows the value it had when you saved.
* In the API, drifted_fields lists the affected fields as pricing.<field> or params.<field>.

Drift tracking requires a config store. Overrides loaded from config.json without a config store have no recorded baselines, so later upstream changes cannot be reported.

For a pricing override without mode, Bifrost records and compares the baseline from only the first mode in sort order. Changes confined to other modes do not trigger a pricing drift indication. Use mode-specific overrides when each mode needs its own pricing drift tracking.

Your value keeps applying either way. Repeat the API save with the same patches to accept the new baseline without changing your override. The Web UI only enables Save after a field changes. To switch to the upstream value instead, remove the field from every applicable override and save.

## Permissions

With role-based access control (Enterprise), the editor has its own Datasheet resource, so a role can browse models without being able to change their limits or prices.

| Action | Permission |
| - | - |
| View the datasheet | Datasheet:View |
| Save, reset or delete overrides | Datasheet:Update |

By default Admin holds both, and Developer and Viewer can only view. Custom roles get no access until you grant it.

In a cluster, a change made on one node is picked up by the others through the same reload that follows a datasheet sync.
