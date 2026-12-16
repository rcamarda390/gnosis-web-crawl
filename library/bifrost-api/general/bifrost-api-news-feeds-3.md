---
title: "News Feeds: GET /api/rss/items: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#news-feeds
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use News Feeds: GET /api/rss/items: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-news-feeds.md
  - by-subject/bifrost-api/general/bifrost-api-news-feeds-2.md
---

# News Feeds

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#news-feeds · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use News Feeds: GET /api/rss/items: responses.

## GET /api/rss/items: responses

Response 200: Merged news items

Content type: application/json. Schema: RSSItemList

- enabled: boolean, required. False when news is switched off for the gateway; items and errors are then empty.
- items: array of RSSItem, required
  - id: string, required. <feed_slug>:<entry guid>; stable across fetches.
  - feed_id: integer, required
  - feed_slug: string, required
  - feed_name: string, required
  - feed_icon: string
  - feed_url: string, required
  - title: string, required
  - link: string, required
  - summary: string. Plain-text summary, HTML stripped, at most 280 characters.
  - published_at: string (date-time), required. 0001-01-01T00:00:00Z when the entry has no parseable date.
- errors: array of RSSFeedError, required
  - feed_id: integer, required
  - feed_name: string, required
  - message: string, required
- feed_icons: object, map of string to string. Custom logo (http(s) URL or data URI) for each feed that has one, keyed by feed ID. Sent once per feed rather than on every item; omitted when no feed has a logo.

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## GET /api/rss/settings

Get news settings

Returns whether news is switched on for the gateway. News is on unless an administrator turned it off.

Operation ID: getRSSSettings. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/rss/settings: responses

Response 200: News settings

Content type: application/json. Schema: RSSSettings

- enabled: boolean, required. Whether the News tab is shown and feeds are fetched for this gateway.

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## PUT /api/rss/settings

Turn news on or off

Gateway-wide switch for the News tab. While news is off the gateway
fetches no feeds, GET /api/rss/items returns enabled: false with no
items, and the dashboard hides the News tab for every user. Feed
configuration is kept, so turning news back on restores the same sources.

Operation ID: updateRSSSettings. Auth: ManagementBearerAuth or BasicAuth.

### PUT /api/rss/settings: request body

Required: yes.

Content type: application/json. Schema: RSSSettings

- enabled: boolean, required. Whether the News tab is shown and feeds are fetched for this gateway.

### PUT /api/rss/settings: responses

Response 200: Updated news settings

Content type: application/json. Schema: RSSSettings

- (fields of RSSSettings listed above)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError
