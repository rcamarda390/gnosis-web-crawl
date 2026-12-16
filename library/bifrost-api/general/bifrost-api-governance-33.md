---
title: "Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 7)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 7)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-32.md
  - by-subject/bifrost-api/general/bifrost-api-governance-34.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/pricing-overrides/{id}: request body (cont. 7).

## PUT /api/governance/pricing-overrides/{id}: request body (cont. 7)

  - output_cost_per_video_per_second_4k: number. Per-second output rate for 4K video. Matched on the short edge of the generated video's size; falls back to output_cost_per_video_per_second when unset.
  - output_cost_per_video_token: number. Per-token output rate for video, for providers that meter generated video in tokens (BytePlus Seedance bills on the task's completion_tokens). Takes precedence over output_cost_per_token for video output tokens. When no token rate applies (unset or zero), video output falls back to the per-second video rates.
  - web_search_cost_per_request: number. Cost per server-side web search call, billed from usage.tool_usage.web_search.num_requests.
  - input_cost_per_query: number. Per-query rate for rerank models. One query covers up to 100 document chunks, so a request over that many chunks bills as several queries.
  - code_interpreter_cost_per_session: number
  - inference_geo_us_multiplier: number. Anthropic data-residency multiplier applied when usage.inference_geo == "us".
  - cost_per_request: number. Flat fee added once per billed request, on top of any usage-based cost.
  - ocr_cost_per_page: number
  - annotation_cost_per_page: number
  - off_peak_cost_multiplier: number. Multiplier applied to every usage-based charge when the request falls outside the windows declared in peak_hours. Every other rate on this object is the peak (higher) price, so this can only scale downward — e.g. 0.5 for a 50% off-peak discount. Flat per-request and per-query fees are not discounted. A discount applies only when the RESOLVED pricing row carries both this field and peak_hours. A patch may supply one and inherit the other from the model's datasheet entry, so setting this alone still discounts when the datasheet already declares a schedule; it bills at peak only when neither source provides one.

## PUT /api/governance/pricing-overrides/{id}: request body (cont. 8)

  - peak_hours: object. Recurring weekly windows during which the model is billed at its peak (base) rates. Any instant outside every window is off-peak and is discounted by off_peak_cost_multiplier. Peak vs off-peak is decided by the request's start time, so a stream crossing a boundary bills entirely at its start-time rate.
    - timezone: string. IANA location name (e.g. "UTC", "Asia/Shanghai"). Empty means UTC.
    - windows: array of object, required. At least one window is required. A schedule with no usable window cannot be evaluated, and an unevaluable schedule bills at peak, so an empty list would silently discard the discount rather than make every instant off-peak.
      - days: array of integer, required. Weekdays the window applies to, 0 = Sunday through 6 = Saturday. For a window that wraps past midnight, this is the weekday the window starts on. At least one is required, for the same reason windows itself is.
      - start: string, required. Window start as "HH:MM" in the schedule's timezone (inclusive).
      - end: string, required. Window end as "HH:MM" in the schedule's timezone (exclusive). A value less than or equal to start wraps past midnight. "24:00" is accepted as an end-of-day marker.

## PUT /api/governance/pricing-overrides/{id}: responses

Response 200: Pricing override updated successfully

Content type: application/json. Schema: PricingOverrideResponse
