---
title: "Relays: GET /api/relay-logs/histogram: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: GET /api/relay-logs/histogram: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-4.md
  - by-subject/bifrost-api/general/bifrost-api-relays-6.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: GET /api/relay-logs/histogram: parameters.

## GET /api/relay-logs/histogram: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| relay_names | query | no | string | Relay names to filter by. Accepts repeated parameters or comma-separated values. |
| methods | query | no | string | HTTP methods to filter by. Accepts repeated parameters or comma-separated values. |
| status | query | no | string | Statuses to filter by (success, error, cancelled). Accepts repeated parameters or comma-separated values. |
| kinds | query | no | string | Row kinds to filter by (call, job). Accepts repeated parameters or comma-separated values. |
| virtual_key_ids | query | no | string | Virtual key IDs to filter by. Accepts repeated parameters or comma-separated values. |
| user_ids | query | no | string | User IDs to filter by. Accepts repeated parameters or comma-separated values. |
| team_ids | query | no | string | Team IDs to filter by. Accepts repeated parameters or comma-separated values. |
| customer_ids | query | no | string | Customer IDs to filter by. Accepts repeated parameters or comma-separated values. |
| business_unit_ids | query | no | string | Business unit IDs to filter by. Accepts repeated parameters or comma-separated values. |
| project_ids | query | no | string | Project IDs to filter by. Accepts repeated parameters or comma-separated values. |
| apps | query | no | string | Client applications (as detected from the User-Agent) to filter by. Accepts repeated parameters or comma-separated values. |
| billable | query | no | boolean | Keep only billable (true) or non-billable (false) calls. |
| start_time | query | no | string (date-time) | Start of the time range (RFC3339). |
| end_time | query | no | string (date-time) | End of the time range (RFC3339). |
| min_cost | query | no | number | Minimum cost in USD. |
| max_cost | query | no | number | Maximum cost in USD. |
| request_id | query | no | string | Exact request ID. |
| job_id | query | no | string | Exact upstream job ID. |

## GET /api/relay-logs/histogram: parameters (cont. 1)

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| session_id | query | no | string | Exact session ID resolved at ingress (x-bf-session-id), as on /api/logs. |
| min_latency | query | no | number | Minimum latency in milliseconds. |
| max_latency | query | no | number | Maximum latency in milliseconds. |
| period | query | no | string | Window resolved on the server, one of 1h, 6h, 24h, 7d, 30d, today, this_week, this_month; any other value is refused with 400. Wins over start_time and end_time, as on /api/logs. |
| timezone | query | no | string | IANA timezone the calendar periods (today, this_week, this_month) are resolved in. |
| search | query | no | string | Free-text match on the path, matched route, model and request ID. Metadata columns only, never bodies. |
| bucket_size | query | no | integer | Width of each bucket in seconds. Omitted, the width follows the window as on /api/logs/histogram. Between 60 and 2678400; below an hour it must divide 3600, otherwise it must be a whole number of hours, and the window may not need more than 5000 buckets. |
| bucket_size_seconds | query | no | integer | Alias of bucket_size, kept for earlier clients. |
