---
title: "Health"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#health
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Health."
relates_to:
---

# Health

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#health · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Health.

Health check endpoints

Operations: 1.

## GET /health

Health check

Returns the health status of the Bifrost server. Checks connectivity to config store,
log store, and vector store if configured.
Unauthenticated by design - /health is in the auth middleware's system whitelist.

Operation ID: getHealth. Auth: none.

### GET /health: responses

Response 200: Server is healthy

Content type: application/json. Schema: HealthResponse
Health check response

- status: string. One of: ok
- components: object, map of string to string. Health status of individual components (config_store, log_store, vector_store)

Response 503: Service unavailable. Schema: BifrostError
