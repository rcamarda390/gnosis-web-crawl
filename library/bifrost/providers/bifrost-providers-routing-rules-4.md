---
title: "Routing Rules: Configuration (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing Rules: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-routing-rules.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-3.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-5.md
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing Rules: Configuration (cont. 1).

## Configuration (cont. 1)

> [tab] API
>
> > [!NOTE]
> >
> > The /api/routing/* endpoints are available in Bifrost v2.0.0 and above. On earlier versions use the /api/governance/* paths.
>
> > [!NOTE]
> >
> > These endpoints moved to /api/routing/* when routing became its own plugin. The previous
> > /api/governance/* paths still work and behave identically, so existing scripts keep
> > running, but they are deprecated and new integrations should use the paths shown here.
>
> ### List Routing Rules
>
> ```bash theme={null}
> GET /api/routing/rules
>
> # Optional query parameters:
> ?scope=global&scope_id=<id>&from_memory=true
> ```
>
> Response:
>
> ```json theme={null}
> {
>   "rules": [
>     {
>       "id": "rule-uuid-123",
>       "name": "Premium Tier Route",
>       "description": "Route premium users to fast provider",
>       "enabled": true,
>       "chain_rule": false,
>       "cel_expression": "headers[\"x-tier\"] == \"premium\"",
>       "targets": [
>         { "provider": "openai", "model": "gpt-4o", "weight": 0.7 },
>         { "provider": "azure",  "model": "gpt-4o", "weight": 0.3 }
>       ],
>       "fallbacks": ["groq/gpt-3.5-turbo"],
>       "scope": "global",
>       "scope_id": null,
>       "priority": 10,
>       "created_at": "2024-01-15T10:30:00Z",
>       "updated_at": "2024-01-15T10:30:00Z"
>     }
>   ],
>   "count": 1
> }
> ```
>
> ### Get Single Rule
>
> ```bash theme={null}
> GET /api/routing/rules/{rule_id}
> ```
>
> ### Create Rule
>
> ```bash theme={null}
> POST /api/routing/rules
>
> Content-Type: application/json
> ```
>
> Request Body:
>
> ```json theme={null}
> {
>   "name": "Budget Overflow Route",
>   "description": "When budget is high, route to cheaper provider",
>   "enabled": true,
>   "cel_expression": "budget_used > 85",
>   "targets": [
>     { "provider": "groq", "weight": 1 }
>   ],
>   "fallbacks": ["openai/gpt-4o"],
>   "scope": "team",
>   "scope_id": "team-uuid-456",
>   "priority": 5
> }
> ```
>
> Response: 201 Created
>

## Configuration (cont. 2)

> ```json theme={null}
> {
>   "message": "Routing rule created successfully",
>   "rule": { /* rule object */ }
> }
> ```
>
> ### Update Rule
>
> ```bash theme={null}
> PUT /api/routing/rules/{rule_id}
>
> Content-Type: application/json
> ```
>
> Request Body (all fields optional):
>
> ```json theme={null}
> {
>   "name": "Updated Rule Name",
>   "enabled": false,
>   "cel_expression": "budget_used > 90",
>   "priority": 20
> }
> ```
>
> ### Delete Rule
>
> ```bash theme={null}
> DELETE /api/routing/rules/{rule_id}
> ```
>
> Response: 200 OK
>
> ```json theme={null}
> {
>   "message": "Routing rule deleted successfully"
> }
> ```
