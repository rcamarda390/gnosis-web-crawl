---
title: "System Tray"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/system-tray.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use System Tray."
relates_to:
---

# System Tray

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/system-tray.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use System Tray.

Headroom can show a small icon in your system tray while it runs. It is opt-in and Windows only for now (macOS and Linux are planned).

Headroom tray icon states: live, update available, proxy offline

## Install

```bash
pip install "headroom-ai[tray]"
```

## Use it

Start the proxy with the tray:

```bash
headroom proxy --tray
```

Or attach a tray to a proxy that is already running:

```bash
headroom tray --port 8787
```

The icon is the Headroom logomark. Windows hides new icons in the overflow flyout (the ^ arrow by the clock); drag it onto the taskbar to pin it. Right-click it:

Headroom tray right-click menu

| Item | What it does |
| --- | --- |
| ▼ 256M tokens · ~$765.96 saved | Lifetime tokens and estimated dollars saved (input compression plus output reduction). Click to open the dashboard. |
| Open Dashboard | Opens /dashboard of the proxy. Also the double-click action. |
| Update available: x.y.z | Appears only when a newer release exists; opens the release page. A one-time notification is also shown. |
| Quit Headroom | With headroom proxy --tray, shuts the proxy down gracefully. With headroom tray, only closes the tray (Exit). |

The icon turns grey while the proxy is unreachable and gets an orange dot when an update is available. Hovering shows the same totals.

## Notes

- Stats are polled from the proxy's /stats endpoint every 5 seconds; nothing leaves your machine.
- Update alerts reuse Headroom's existing update check and honour HEADROOM_UPDATE_CHECK=off.
- On unsupported platforms or without the extra, --tray prints why and the proxy starts normally.
