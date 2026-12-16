---
title: "News Feeds"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#news-feeds
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use News Feeds."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-news-feeds-2.md
---

# News Feeds

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#news-feeds · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use News Feeds.

RSS and Atom news sources shown in the News tab of the dashboard notification tray

Operations: 7.

## GET /api/rss/feeds

List news feeds

Returns every configured news feed: the built-in catalog (Bifrost
announcements, OpenAI, Anthropic, Gemini, Cursor) and any custom RSS or
Atom feeds an administrator added. Only enabled feeds contribute items to
the News tab of the dashboard notification tray.

Operation ID: listRSSFeeds. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/rss/feeds: responses

Response 200: Configured feeds

Content type: application/json. Schema: RSSFeedList

- feeds: array of RSSFeed, required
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

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError

## POST /api/rss/feeds

Add a custom news feed

Adds a custom RSS 2.0, RSS 1.0 or Atom feed, or a news listing page that
publishes no feed (its article cards are read instead). Before saving, the
gateway fetches the URL once through its SSRF-guarded client and rejects it
unless it returns a parseable feed or listing, so private, loopback and
link-local addresses are refused. Custom feeds are enabled unless
enabled is false.

Operation ID: createRSSFeed. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/rss/feeds: request body

Required: yes.

Content type: application/json. Schema: RSSFeedCreateRequest

- name: string, required
- url: string, required. Public http or https URL of an RSS 2.0, RSS 1.0 or Atom feed, or of a news listing page that publishes no feed (its article cards are read instead).
- icon_url: string. Optional logo, as an http(s) image URL or a base64 data:image/... URI under 96 KB.
- enabled: boolean. Default: true

## POST /api/rss/feeds: responses

Response 201: Feed created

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

Response 409: Conflict with the current state of the resource. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

Response 503: Config store not available. Schema: BifrostError
