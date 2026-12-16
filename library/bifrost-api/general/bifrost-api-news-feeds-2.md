---
title: "News Feeds: PUT /api/rss/feeds/{id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#news-feeds
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use News Feeds: PUT /api/rss/feeds/{id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-news-feeds.md
  - by-subject/bifrost-api/general/bifrost-api-news-feeds-3.md
---

# News Feeds

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#news-feeds · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use News Feeds: PUT /api/rss/feeds/{id}.

## PUT /api/rss/feeds/{id}

Update a news feed

Enables or disables a feed. Custom feeds can also be renamed or
repointed; a new URL is fetched and validated the same way as on create.
Built-in feeds only accept enabled.

Operation ID: updateRSSFeed. Auth: ManagementBearerAuth or BasicAuth.

### PUT /api/rss/feeds/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer | Feed ID |

### PUT /api/rss/feeds/{id}: request body

Required: yes.

Content type: application/json. Schema: RSSFeedUpdateRequest

- name: string. Custom feeds only.
- url: string. Custom feeds only.
- icon_url: string. Custom feeds only. An empty string removes the logo.
- enabled: boolean

### PUT /api/rss/feeds/{id}: responses

Response 200: Feed updated

Content type: application/json. Schema: RSSFeed

- id: integer, required
- slug: string, required. Stable identifier. Built-in feeds use fixed slugs (bifrost, openai, anthropic, gemini, cursor).
- name: string, required
- url: string, required. RSS 2.0, RSS 1.0 or Atom feed URL, or a news listing page that publishes no feed.
- icon: string. Built-in icon key. Empty for custom feeds.
- icon_url: string. Custom feeds only: the logo shown for the feed, as an http(s) image URL or a base64 data:image/... URI (PNG, JPEG, GIF, WebP, SVG or ICO, under 96 KB). When empty, the feed site's favicon is shown.
- source: string, required. One of: builtin, custom
- enabled: boolean, required
- created_at: string (date-time)
- updated_at: string (date-time)

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## DELETE /api/rss/feeds/{id}

Delete a custom news feed

Removes a custom feed. Built-in feeds cannot be deleted; disable them instead.

Operation ID: deleteRSSFeed. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/rss/feeds/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer | Feed ID |

### DELETE /api/rss/feeds/{id}: responses

Response 200: Feed deleted

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## GET /api/rss/items

List news items

Fetches every enabled feed server-side, merges the entries and returns
them newest first. Each feed is cached for 15 minutes (2 minutes after a
failure) and contributes at most 20 entries. A feed that fails to load
is reported in errors with an opaque message instead of failing the
response. The built-in Bifrost announcements feed is the exception: its
failures are only logged by the gateway and never appear in errors.
Entries whose link is not http or https are dropped.

Operation ID: listRSSItems. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/rss/items: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Maximum number of items. Values above 100 are clamped. Default: 50 |
