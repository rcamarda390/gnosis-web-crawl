---
title: "News Feeds"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/news-feeds.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use News Feeds."
relates_to:
  - by-subject/bifrost/features/bifrost-features-news-feeds-2.md
---

# News Feeds

> Source: https://docs.getbifrost.ai/features/news-feeds.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use News Feeds.

> Show product announcements and provider news from RSS and Atom feeds in the dashboard notification tray.

## Overview

The notification tray in the dashboard topbar has three tabs:

| Tab | Icon | Shows |
| - | - | - |
| Notifications | Bell | Notifications published by the gateway |
| Jobs | Timer | Background jobs such as log cost recalculation |
| News | Newspaper | Entries from the RSS and Atom feeds enabled for this gateway |

Bifrost fetches the feeds on the server, because most vendor feeds do not send CORS headers. It merges the entries newest first and labels each one with its source's icon. Opening an entry opens the article in a new tab and marks it read. Clear a single entry with its × button, or clear the whole tab with Clear all. Mark all read sits next to it at the bottom of the tab. Cleared entries stay hidden even after the feeds refresh. Read and cleared state is stored in your browser, the same way it is for notifications, so it does not affect other users or other browsers.

> [!NOTE]
>
> News feeds need a config store. When no config store is configured, the News tab is hidden.

## Built-in feeds

| Feed | Default |
| - | - |
| Bifrost Announcements | Enabled |
| OpenAI News | Disabled |
| Anthropic News | Disabled |
| Gemini News | Disabled |
| Cursor Changelog | Disabled |

You can enable or disable a built-in feed, but you cannot edit or delete it. Its URL is maintained by Bifrost and refreshed on every start.

> [!NOTE]
>
> Anthropic does not publish an RSS feed, so the built-in entry reads the [anthropic.com/news](https://www.anthropic.com/news) page directly. See News pages without a feed.

## Turning news off

An administrator can turn news off for the whole gateway with the Show news in the notification tray switch at the top of News sources. While news is off:

* the News tab is hidden for every user;
* Bifrost stops fetching news items, so the News tab makes no outbound feed requests. Adding a custom feed or changing its URL still fetches that URL once to validate it;
* your built-in and custom sources are kept, so turning news back on restores them unchanged.

To turn news back on, open the notification tray and click the settings icon in its header. Administrators still see that icon while news is off.

## Managing sources

1. Open the notification tray. If news is on, switch to the News tab.
2. Click the settings icon in the tray header to open News sources. While news is off, the News tab is hidden but administrators still see this icon in the header.
3. Toggle any built-in feed on or off.
4. Under Add a feed, enter a name and an RSS or Atom URL, then click Add feed.

Bifrost fetches a custom feed once before saving it, and rejects the URL if it returns neither a valid RSS or Atom document nor a news listing page. Custom feeds can be disabled or removed at any time.

### Custom logos

Each custom feed can have its own logo. When you add a feed, either enter an image URL or click Upload to pick a file. For an existing feed, use the image button on its row to upload a new logo or remove the current one.

* Accepted uploads: PNG, JPEG, GIF, WebP, SVG or ICO, up to 96 KB. Uploads are stored with the feed.
* Without a logo, the tray shows the favicon of the feed's site.
* Built-in feeds always use their bundled icons.

Feed settings are gateway-wide: everyone who uses this dashboard sees the same sources. Changing them requires the Settings:Update permission.

## News pages without a feed

Some sites, such as anthropic.com/news, publish news only as an HTML page. When a feed URL returns HTML instead of RSS or Atom, Bifrost reads the page's article cards. A card is a link that wraps a heading, or a link that wraps a date (<time>) and an element whose class names it a title. Bifrost uses the card's title, its <time> date, and its first paragraph as the summary.

A page qualifies only if it has at least three such cards. Links to other hosts are ignored. Because this depends on the page's markup, a site redesign can stop a page feed from loading until the site's markup changes back. When a site offers a real RSS or Atom feed, use that instead.
