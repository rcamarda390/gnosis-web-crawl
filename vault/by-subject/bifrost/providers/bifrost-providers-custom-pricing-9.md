---
title: "Custom Pricing: Time-of-day costs"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Custom Pricing: Time-of-day costs."
relates_to: ["bifrost-providers-custom-pricing", "bifrost-providers-custom-pricing-8", "bifrost-providers-custom-pricing-10"]
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Custom Pricing: Time-of-day costs.

## Time-of-day costs

Some providers bill the same model at different rates depending on when the request is made. DeepSeek, for example, charges half its normal rate outside a set of published peak windows.

| Field | Description |
| - | - |
| `off_peak_cost_multiplier` | Multiplier applied to every usage-based charge when the request falls outside `peak_hours`. Must be greater than `0` and at most `1` |
| `peak_hours` | The recurring weekly windows during which the model is billed at its base rates |

Three rules govern how this works:

* **Base rates are the peak rates.** Every other cost field is the higher, peak-hour price, and `off_peak_cost_multiplier` discounts downward from it. A row that carries a schedule but no multiplier — or whose schedule cannot be evaluated — bills at the full base rate rather than silently under-billing.
* **Both fields are required on the resolved row.** A multiplier with no schedule has no way to know when to apply, and a schedule with no multiplier has nothing to apply. An override may set one and inherit the other from the model's datasheet entry, so setting the multiplier alone still discounts when the datasheet already declares a schedule. It bills at the base rate only when neither the override nor the datasheet supplies the missing half.
* **Flat fees are not discounted.** `cost_per_request`, `input_cost_per_query`, and `search_context_cost_per_query` are per-request and per-query charges rather than usage charges, so they are billed in full at any hour.

`peak_hours` takes a timezone and a list of windows:

```json theme={null}
{
  "off_peak_cost_multiplier": 0.5,
  "peak_hours": {
    "timezone": "UTC",
    "windows": [
      { "days": [1, 2, 3, 4, 5], "start": "01:00", "end": "04:00" },
      { "days": [1, 2, 3, 4, 5], "start": "06:00", "end": "10:00" }
    ]
  }
}
```

## Time-of-day costs (cont. 1)

* `timezone` is an IANA location name. Leave it empty for UTC.
* `days` are weekday numbers, `0` = Sunday through `6` = Saturday.
* `start` and `end` are `"HH:MM"` in the schedule's own timezone, covering the half-open interval `[start, end)` — a window ending at `04:00` does not include `04:00` itself, so adjacent windows never double-count.
* An `end` less than or equal to `start` wraps past midnight. In that case `days` names the weekday the window *starts* on, so `Mon 22:00-02:00` also covers Tuesday's small hours.

<Info>
  Peak vs off-peak is decided by the **request's start time**, not its completion time. This keeps pricing deterministic and reproducible, and makes streaming and non-streaming requests agree. A long stream that crosses a window boundary bills entirely at its start-time rate.
</Info>

The override UI exposes `off_peak_cost_multiplier` as a numeric field. `peak_hours` is a schedule object rather than a number, so it is edited through the API or the JSON patch editor; an existing schedule is preserved when you edit an override's other fields in the UI.

***

## Flat rate for all Anthropic models

Apply a single input/output rate to every Claude model globally:

```json theme={null}
{
  "id": "anthropic-flat-rate",
  "name": "Anthropic flat rate",
  "scope_kind": "provider",
  "provider_id": "anthropic",
  "match_type": "wildcard",
  "pattern": "claude*",
  "request_types": ["chat_completion", "text_completion", "responses"],
  "pricing_patch": "{\"input_cost_per_token\":0.000003,\"output_cost_per_token\":0.000015}"
}
```

## Per-virtual-key negotiated rate

A specific virtual key has negotiated lower prices for GPT-4o:

```json theme={null}
{
  "id": "vk-prod-gpt4o-rate",
  "name": "Prod VK - GPT-4o negotiated rate",
  "scope_kind": "virtual_key",
  "virtual_key_id": "vk-abc123",
  "match_type": "exact",
  "pattern": "gpt-4o",
  "request_types": ["chat_completion"],
  "pricing_patch": "{\"input_cost_per_token\":0.000002,\"output_cost_per_token\":0.000008}"
}
```
