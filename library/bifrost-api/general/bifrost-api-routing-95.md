---
title: "Routing: DELETE /api/routing/rules/{rule_id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: DELETE /api/routing/rules/{rule_id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-94.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: DELETE /api/routing/rules/{rule_id}.

## DELETE /api/routing/rules/{rule_id}

Delete routing rule

Deletes a routing rule.

Operation ID: deleteRoutingRule. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/routing/rules/{rule_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| rule_id | path | yes | string | Routing rule ID |

### DELETE /api/routing/rules/{rule_id}: responses

Response 200: Routing rule deleted successfully

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 404: Routing rule not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
