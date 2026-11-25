---
title: "Changelog"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-2.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog.

## Unreleased

## Added

- The macOS menu bar forecasts when a quota window runs out. The forecast uses the pace of the last hour on short windows and the last six hours on long ones, waits for two readings ten minutes apart, and covers the five-hour window too. It shows as "· out 15:40" in the second row and under the heatmap, or "lasts until reset" when the pace reaches the reset first. When the forecast lands before the reset, a second alert fires once per cycle, and the 80% alert threshold is now a picker with 70, 80 and 90.
- The guard stops loops while they run. An identical tool call repeated 4 times in a row gets a warning and the 8th is denied; a shell command that failed 3 times in the session gets a warning and the 5th try is denied. The reason names the call, the count and the session cost so far, and the end-of-session note says what the calls after the first warning cost. The four limits are in the guard settings (null turns one off), codeburn guard status prints them, and codeburn guard allow lifts the stops for the session.
- Three new Optimize findings for premium spend. one-hour-cache-unused prices one-hour prompt-cache writes that no pause over five minutes ever needed. fast-mode-background prices fast mode on subagent calls, where nobody waits for the speed. long-context-premium prices prompts that crossed a model's long-context tier, with the threshold read from the price data.
- Sessions show their cache hit rate. A Cache column in codeburn sessions, the interactive table and the desktop Sessions page (sortable), and cacheHitPercent on each --format json row. Every view now uses one formula, cache reads over input plus reads plus writes, so the session drawer, Compare and the menu bar can read lower than before where cache writes are large. A session with no cache data shows a dash, not 0%.

## Added (cont. 1)

- Exports say where every dollar comes from. Each call carries costBasis: recorded (the tool's own bill), calculated (tokens at list price), estimated (the calls the ~ marks), included (subscription usage at $0) or unpriced. Sessions, days and the menu bar's current period carry the recorded, calculated and estimated shares of their cost. It appears in codeburn export (JSON and a CSV column), sessions --format json, the menu bar JSON and the MCP get_usage totals.
- A one-time GitHub star request on desktop, menu bar and Windows tray. From the third launch or popover open, a small prompt asks for a star with Star on GitHub and Not now; either button ends it for good. On the menu bar and the tray it replaces the star strip that showed from the first launch, and anyone who closed that strip is not asked again.
- CodeBurn as a Claude Code plugin. /plugin install codeburn --marketplace getagentseal/codeburn adds the MCP server (get_usage, get_savings) and a /codeburn:cost skill that summarizes today's spend. The plugin pins the CodeBurn version it runs and links the privacy page, which the README now links too. The server is also listed in the official MCP Registry as io.github.getagentseal/codeburn.
- codeburn web works behind an authenticating reverse proxy. --host sets the listen address and --allowed-host (repeatable) admits exact hostnames in the Host and Origin headers. Without the flags nothing changes, and any other host still gets a 403. The dashboard has no login of its own, so keep the port reachable only from the proxy. Thanks @MarcelRoozekrans.
