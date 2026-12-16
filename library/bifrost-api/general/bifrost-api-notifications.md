---
title: "Notifications"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#notifications
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Notifications."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-notifications-2.md
---

# Notifications

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#notifications · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Notifications.

Role-targeted dashboard notifications, delivered over the dashboard WebSocket

Operations: 2.

## GET /api/notifications

List dashboard notifications

Returns notifications the caller is entitled to see, newest first.
Notifications addressed to all are visible to everyone; those addressed
to roles are only returned when the caller holds one of the listed
roles. A local admin sees every notification.

Read and dismissed state is not stored server-side, so every caller sees
the full page regardless of what they have already opened.

Operation ID: listNotifications. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/notifications: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Notifications per page. Values above the server page size of 50 are clamped down to it. Default: 50 |
| cursor | query | no | string | The next_cursor from a previous response. |

## GET /api/notifications: responses

Response 200: A page of notifications

Content type: application/json. Schema: NotificationList
A page of notifications, newest first, already filtered to what the caller's role may see.

- notifications: array of Notification, required
  - id: string (uuid), required
  - audience: NotificationAudience, required. Who the notification reaches. all is every dashboard user; roles limits it to the listed RBAC roles, enforced on both the list endpoint and the WebSocket fan-out.. One of: all, roles
  - role_ids: array of integer (int64)
  - severity: NotificationSeverity, required. Visual weight the dashboard gives the notification.. One of: info, success, warning, error
  - title: string, required
  - message: string, required
  - action_label: string
  - action_path: string
  - created_at: string (date-time), required
  - expires_at: string (date-time), required. Always 30 days after created_at. Expired rows are pruned hourly and are not returned once pruned.
- next_cursor: string. Opaque cursor for the next page. Absent when there are no further results. Pass it back as the cursor query parameter.

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## POST /api/notifications

Publish a dashboard notification

Persists a notification and pushes it over the dashboard WebSocket to
every connected client the audience covers.

Administrators only. Listing needs just Notifications:View, because a
caller only ever receives rows their role already entitles them to, but a
single publish reaches every dashboard user on the deployment, so it is
restricted to the local admin. On a deployment with dashboard auth
disabled every request is treated as local admin.

Notifications expire 30 days after creation and are pruned hourly.

Operation ID: createNotification. Auth: ManagementBearerAuth or BasicAuth.
