---
title: "Notifications: POST /api/notifications: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#notifications
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Notifications: POST /api/notifications: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-notifications.md
---

# Notifications

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#notifications · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Notifications: POST /api/notifications: request body.

## POST /api/notifications: request body

Required: yes.

Content type: application/json. Schema: NotificationInput
A notification to publish. IDs and both timestamps are assigned by the server and cannot be supplied.

- audience: NotificationAudience, required. Who the notification reaches. all is every dashboard user; roles limits it to the listed RBAC roles, enforced on both the list endpoint and the WebSocket fan-out.. One of: all, roles
- role_ids: array of integer (int64). Required when audience is roles, and must be empty otherwise. Duplicates are removed and the list is sorted before it is stored.
- severity: NotificationSeverity, required. Visual weight the dashboard gives the notification.. One of: info, success, warning, error
- title: string, required. Must contain a non-whitespace character. The 160 limit is measured in bytes (UTF-8) and applies to the value as sent, which is stored unchanged (not trimmed).
- message: string, required. Must contain a non-whitespace character. The 4000 limit is measured in bytes (UTF-8) and applies to the value as sent, which is stored unchanged (not trimmed).
- action_label: string. Label for the notification's action. Must be supplied together with action_path, or not at all.
- action_path: string. Dashboard-internal absolute path the action opens, for example /workspace/providers. Absolute URLs, host-relative // paths, and anything not starting with / are rejected, so a notification cannot be used to send users off-site.

## POST /api/notifications: responses

Response 201: Notification published and broadcast

Content type: application/json. Schema: Notification
A persisted dashboard notification.

- id: string (uuid), required
- audience: NotificationAudience, required. Who the notification reaches. all is every dashboard user; roles limits it to the listed RBAC roles, enforced on both the list endpoint and the WebSocket fan-out.. One of: all, roles
  - (fields of NotificationAudience listed above)
- role_ids: array of integer (int64)
- severity: NotificationSeverity, required. Visual weight the dashboard gives the notification.. One of: info, success, warning, error
  - (fields of NotificationSeverity listed above)
- title: string, required
- message: string, required
- action_label: string
- action_path: string
- created_at: string (date-time), required
- expires_at: string (date-time), required. Always 30 days after created_at. Expired rows are pruned hourly and are not returned once pruned.

Response 400: Bad request. Schema: BifrostError

Response 403: Forbidden — authenticated, but not permitted to perform this action. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError
