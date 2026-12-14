---
title: "News Feeds: Fetching and limits"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/news-feeds.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use News Feeds: Fetching and limits."
relates_to:
  - by-subject/bifrost/features/bifrost-features-news-feeds.md
---

# News Feeds

> Source: https://docs.getbifrost.ai/features/news-feeds.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use News Feeds: Fetching and limits.

## Fetching and limits

| Behaviour | Value |
| - | - |
| Cache per feed | 15 minutes (2 minutes after a failed fetch) |
| Entries per feed | 20 newest |
| Entries returned | 50 by default, up to 100 |
| Fetch timeout | 10 seconds |
| Request deadline | 15 seconds; a feed not loaded by then is listed as failed for that request |
| Maximum feed size | 2 MB |
| Summary length | 280 characters of plain text, HTML stripped |

Feeds are fetched through Bifrost's SSRF-guarded HTTP client, so private, loopback, link-local, and cloud metadata addresses are refused. Entries whose link is not an http or https URL are dropped. When a feed fails to load, the rest of the tab still renders, and the failed feed is named at the bottom of the list. The Bifrost Announcements feed is the exception: its failures are only logged on the gateway.

## API

| Method | Path | Purpose |
| - | - | - |
| GET | /api/rss/feeds | List configured feeds |
| POST | /api/rss/feeds | Add a custom feed |
| PUT | /api/rss/feeds/{id} | Enable or disable a feed, or rename or repoint a custom feed |
| DELETE | /api/rss/feeds/{id} | Delete a custom feed |
| GET | /api/rss/items | Merged entries from every enabled feed |
| GET | /api/rss/settings | Whether news is on for the gateway |
| PUT | /api/rss/settings | Turn news on or off: {"enabled": false} |

```bash theme={null}
curl -X POST http://localhost:8080/api/rss/feeds \
  -H "Content-Type: application/json" \
  -d '{"name": "Bifrost releases", "url": "https://github.com/maximhq/bifrost/releases.atom"}'
```
