---
title: "Custom Pricing: Other costs"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Pricing: Other costs."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-8.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-10.md
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Pricing: Other costs.

## Other costs

> [!NOTE]
>
> input_cost_per_query and cost_per_request are available in Bifrost v2.0.0 and above.

| Field | Description |
| - | - |
| web_search_cost_per_request | Cost per server-side web search call, billed from usage.tool_usage.web_search.num_requests |
| input_cost_per_query | Cost per rerank query. One query covers up to 100 document chunks, so a larger request bills as several. Does not apply to Vertex, which bills content-size-derived ranking units |
| code_interpreter_cost_per_session | Cost per container session, on the container and container-<memory> models. Billed on explicit container creates and on containers a request starts through a code interpreter, hosted shell or code execution tool |
| inference_geo_us_multiplier | Data-residency cost multiplier applied when a request is served from a US inference region |
| cost_per_request | Flat fee added once per billed request, on top of any usage-based cost |

## OCR costs

| Field | Description |
| - | - |
| ocr_cost_per_page | Cost per page processed by OCR |
| annotation_cost_per_page | Cost per annotated page |

## Time-of-day costs

Some providers bill the same model at different rates depending on when the request is made. DeepSeek, for example, charges half its normal rate outside a set of published peak windows.

| Field | Description |
| - | - |
| off_peak_cost_multiplier | Multiplier applied to every usage-based charge when the request falls outside peak_hours. Must be greater than 0 and at most 1 |
| peak_hours | The recurring weekly windows during which the model is billed at its base rates |

Three rules govern how this works:

* Base rates are the peak rates. Every other cost field is the higher, peak-hour price, and off_peak_cost_multiplier discounts downward from it. A row that carries a schedule but no multiplier — or whose schedule cannot be evaluated — bills at the full base rate rather than silently under-billing.
* Both fields are required on the resolved row. A multiplier with no schedule has no way to know when to apply, and a schedule with no multiplier has nothing to apply. An override may set one and inherit the other from the model's datasheet entry, so setting the multiplier alone still discounts when the datasheet already declares a schedule. It bills at the base rate only when neither the override nor the datasheet supplies the missing half.
* Flat fees are not discounted. cost_per_request, input_cost_per_query, and web_search_cost_per_request are per-request and per-query charges rather than usage charges, so they are billed in full at any hour.

peak_hours takes a timezone and a list of windows:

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

* timezone is an IANA location name. Leave it empty for UTC.
* days are weekday numbers, 0 = Sunday through 6 = Saturday.
* start and end are "HH:MM" in the schedule's own timezone, covering the half-open interval [start, end) — a window ending at 04:00 does not include 04:00 itself, so adjacent windows never double-count.
* An end less than or equal to start wraps past midnight. In that case days names the weekday the window *starts* on, so Mon 22:00-02:00 also covers Tuesday's small hours.

> [!NOTE]
>
> Peak vs off-peak is decided by the request's start time, not its completion time. This keeps pricing deterministic and reproducible, and makes streaming and non-streaming requests agree. A long stream that crosses a window boundary bills entirely at its start-time rate.

The override UI exposes off_peak_cost_multiplier as a numeric field. peak_hours is a schedule object rather than a number, so it is edited through the API or the JSON patch editor; an existing schedule is preserved when you edit an override's other fields in the UI.
