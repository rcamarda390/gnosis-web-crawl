---
title: "Built-in Observability: Web UI"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Built-in Observability: Web UI."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-default.md
  - by-subject/bifrost/features/bifrost-features-observability-default-4.md
  - by-subject/bifrost/features/bifrost-features-observability-default-6.md
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Observability: Web UI.

## Web UI

When running the Gateway, access the built-in dashboard at http://localhost:8080. The UI provides:

* Real-time log streaming
* Advanced filtering and search
* Detailed request/response inspection
* Token and cost analytics

#### Stop reason column

Open the column selector in the LLM Logs toolbar and enable Stop Reason to see why each response ended, such as stop, length, content_filter, or tool_calls. The column is hidden by default, and your selection persists across refreshes. Rows without a stop reason display -.

LLM Logs with the Stop Reason column enabled

#### Grouped view

The Group button in the logs toolbar folds related requests into one row. The row's label says what it holds:

| Label | What it groups | Grouped by |
| - | - | - |
| 2 turns | Requests in the same session, under the first request | session_id |
| 1 fallback | Fallback attempts of one request, under the original attempt | parent_request_id |

Batch, video and Gemini Interactions requests show N linked for the settled-cost row that follows them.

Click the label to expand the row. Session requests have a blue left border and are numbered turn 2, turn 3 and so on. Fallback attempts have a grey border and read fallback 1, fallback 2. A session request with its own fallbacks gets its own toggle. Hover a label to see which key it groups by.

Grouping is off by default. Your choice is kept in the URL (grouped=true). It turns off while you filter to a single session_id or parent_request_id, since that is already one group. On very large log tables it can load slower than the flat view.

To group through the API, send roots_only=true, and add group_sessions=true to fold sessions too. Each row returns child_count, session_child_count, session_total_cost and session_total_tokens.

## API Endpoints

Query logs programmatically using the GET request.

```bash theme={null}
curl 'http://localhost:8080/api/logs?' \
'providers=openai,anthropic&' \
'models=gpt-4o-mini&' \
'status=success,error&' \
'start_time=2024-01-15T00:00:00Z&' \
'end_time=2024-01-15T23:59:59Z&' \
'min_latency=1000&' \
'max_latency=5000&' \
'min_tokens=10&' \
'max_tokens=1000&' \
'min_cost=0.001&' \
'max_cost=10&' \
'content_search=python&' \
'limit=100&' \
'offset=0'
```

Available Filters:

| Filter | Description | Example |
| - | - | - |
| providers | Filter by AI providers | openai,anthropic |
| models | Filter by specific models | gpt-4o-mini,claude-3-sonnet |
| status | Request status | success,error,processing |
| objects | Request types | chat.completion,embedding |
| start_time / end_time | Time range (RFC3339) | 2024-01-15T10:00:00Z |
| min_latency / max_latency | Response time (ms) | 1000 to 5000 |
| min_tokens / max_tokens | Token usage range | 10 to 1000 |
| min_cost / max_cost | Cost range (USD) | 0.001 to 10 |
| content_search | Search in messages | "error handling" |
| tool_call_names | Requests whose response called any of these functions | get_weather,search |
| request_id | Exact lookup on a log ID | 018f2c3d-4e5f-4a6b-8c9d-0e1f2a3b4c5d |
| limit / offset | Pagination | 100, 200 |

> [!NOTE]
>
> A log's ID is its request ID, so request_id is an exact primary-key lookup rather than a text
> search. It takes precedence over the time range — start_time, end_time, and period are ignored
> when it is set, so a request is found wherever it falls. roots_only is ignored too, so an ID naming
> a fallback child returns that child rather than collapsing it into its root. In the dashboard, pasting
> a request ID into the logs search box switches to this lookup automatically; prefix it with id: for
> request IDs that aren't UUIDs (any string supplied via the x-request-id header).

Response Format

## API Endpoints (cont. 1)

```json theme={null}
{
    "logs": [...],
    "pagination": {
        "limit": 100,
        "offset": 0,
        "sort_by": "timestamp",
        "order": "desc"
    },
    "stats": {
        "total_requests": 1234,
        "success_rate": 0.85,
        "average_latency": 100,
        "total_tokens": 10000,
        "total_cost": 100
    }
}
```

Perfect for analytics, debugging specific issues, or building custom monitoring dashboards.
