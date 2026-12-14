---
title: "Datasheet Editor"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/datasheet-editor.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Datasheet Editor."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-datasheet-editor-2.md
---

# Datasheet Editor

> Source: https://docs.getbifrost.ai/providers/datasheet-editor.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Datasheet Editor.

> Edit model limits, capabilities and base prices from the synced datasheet, or add models it does not list. Your edits survive every datasheet sync.

## Overview

Bifrost keeps a model datasheet: context windows, token limits, deprecation flags, capability flags (tool calling, structured output, reasoning, ...) and base prices for every model it knows. The datasheet is synced from a remote source every 24 hours (see [Custom Pricing](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md) for the URLs and interval).

A sync overwrites every synced value. The Datasheet Editor lets you keep your own values anyway:

* Edit any datasheet value: context length, max input and output tokens, deprecation, base prices, capability flags and any other model parameter.
* Add custom models the datasheet does not list, such as a fine-tuned or self-hosted model, so they are priced and described correctly.
* Edits survive updates. Bifrost stores your edits separately and re-applies them after every sync. The synced (upstream) value stays visible next to yours.
* Drift detection. When upstream changes a value you edited, the entry is flagged Upstream changed and shows the value it had when you saved.

> [!NOTE]
>
> Base prices you set here replace the datasheet price wherever Bifrost prices a request from the catalog. [Pricing overrides](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md) still apply on top, so a virtual-key or provider-key override keeps working against your edited base price. A provider that reports its own usage.cost above zero is priced from that figure instead, unless ignore_provider_cost is enabled on it; see [Providers that report their own cost](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md).

## How edits are applied

Each edit is a datasheet override for one (provider, model, mode) entry. It holds two [JSON merge patches](https://www.rfc-editor.org/rfc/rfc7386):

| Patch | Applies to | Examples |
| - | - | - |
| pricing_patch | The pricing entry | context_length, max_input_tokens, max_output_tokens, is_deprecated, input_cost_per_token, output_cost_per_token, any other cost field |
| params_patch | The model-parameters entry | supports_function_calling, supports_response_schema, reasoning_effort_levels, max_output_tokens, supported_endpoints |

In a patch, a key sets the value, null clears it, and an omitted key leaves the value unchanged by that patch. Mode-wide pricing overrides apply before mode-specific overrides. If both set the same field, removing the mode-specific key exposes the mode-wide value. To restore the upstream datasheet value, remove that field from every applicable override; deleting one override leaves any other applicable overrides in effect.

> [!NOTE]
>
> The model-parameters entry has no mode, so a params_patch applies to every mode of the model, whichever mode the override targets. When several overrides for the same model carry a params_patch, they apply in order: the mode-wide override first, then the others by mode.

The datasheet sync keeps writing upstream values to the database untouched; the overrides are merged in memory whenever the datasheet is loaded. Nothing is merged on the request path, so edits add no per-request cost.

> [!TIP]
>
> Set max_output_tokens in both patches. The pricing entry and the model-parameters entry each carry one, and providers read the latter when they fill in a default max_tokens. The Web UI does this for you.
