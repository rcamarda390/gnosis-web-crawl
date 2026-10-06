---
title: "Alert History: API"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/alert-history.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alert History: API."
relates_to: ["bifrost-enterprise-alerting-alert-history"]
---

# Alert History

> Source: https://docs.getbifrost.ai/enterprise/alerting/alert-history.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alert History: API.

## API

The alert history API is available at `/api/alerting/history`.

| Method | Endpoint | Description |
| - | - | - |
| `GET` | `/history` | Paginated history with filters. |

**Query parameters:**

| Parameter | Type | Description |
| - | - | - |
| `limit` | integer | Maximum records to return. Default `25`. |
| `offset` | integer | Records to skip for pagination. Default `0`. |
| `status` | string (comma-separated) | Filter by status: `sent`, `failed`, `skipped`. |
| `scope_type` | string (comma-separated) | Filter by scope: `virtual_key`, `team`, `customer`. |
| `channel_type` | string (comma-separated) | Filter by channel: `slack`, `microsoft_teams`, `pagerduty`, `webhook`. |

```bash theme={null}
curl "https://your-bifrost-gateway/api/alerting/history?status=sent,failed&scope_type=virtual_key&limit=10" \
  -H "Authorization: Bearer $API_KEY"
```

**Response:**

The `id` is numeric with PostgreSQL and a UUID string with ClickHouse.

```json theme={null}
{
  "history": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "rule_id": "budget-80-percent",
      "rule_name": "Budget at 80%",
      "channel_id": "slack-prod",
      "channel_name": "Production Slack",
      "channel_type": "slack",
      "scope_type": "virtual_key",
      "scope_id": "vk-abc",
      "target_type": "budget",
      "target_id": "budget-a",
      "cel_expression": "budget_usage_percent >= 80.0",
      "status": "sent",
      "status_detail": "",
      "created_at": "2026-06-11T12:00:00Z"
    }
  ],
  "total": 42,
  "limit": 10,
  "offset": 0
}
```

***

## Next steps

<CardGroup cols={2}>
  <Card title="Alert Rules" icon="gavel" href="/enterprise/alerting/alert-rules">
    Tune conditions, scopes, and cooldowns based on what you see in history.
  </Card>

  <Card title="Alert Channels" icon="megaphone" href="/enterprise/alerting/alert-channels">
    Reconfigure channels if you see delivery failures.
  </Card>
</CardGroup>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
