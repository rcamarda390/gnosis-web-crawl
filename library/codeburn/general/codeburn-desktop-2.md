---
title: "Desktop App: Estimated Figures"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/desktop
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Desktop App: Estimated Figures."
relates_to:
  - by-subject/codeburn/general/codeburn-desktop.md
---

# Desktop App

> Source: https://codeburn.app/docs/desktop · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Desktop App: Estimated Figures.

## Estimated Figures

A dollar figure priced from estimated tokens, rather than from tokens or a cost the tool recorded, carries a ~, for example ~$2,655.00, once estimates are at least 1% of the figure. See [Estimated Costs](by-subject/codeburn/general/codeburn-estimated-costs.md).

## Keyboard Shortcuts

⌘1–⌘8 switch sections, ⌘, opens Settings, and⌘R refreshes (Ctrl on Windows and Linux - the app adapts its keycaps to the platform).

## Periods, Devices, and Currency

- Periods: Today, 7D, 30D, Month, 6M, and a true Lifetime view over your full history, plus a custom date-range picker.
- Combined scope: pair your other machines (mutual-TLS, LAN only), then flip the Local/Combined toggle in Settings to aggregate them into the Overview hero; an unreachable peer is marked rather than silently dropped.
- Currency: display any currency; underlying figures stay exact USD.

## Performance

The app keeps a resident codeburn servechild process warm in the background instead of spawning the CLI per panel, so switching panels and periods answers in milliseconds even on multi-gigabyte session histories: the parsed session cache stays warm in memory, and filesystem watches over every provider's discovery roots let a no-change fetch skip the scan entirely. Cold start or any serve failure all fall back to the exact spawn-per-request behavior transparently.

A cold cache no longer holds the first paint hostage. The app answers from the files that can hold data for the period you are looking at, then indexes the rest behind that answer: on a 21,000-file history the first numbers land in about 7 seconds instead of 31, with an _indexing history_ banner until the totals cover everything. Nothing is marked complete before it is parsed, so a run interrupted mid-index simply finishes the job next launch.

## Updates

The app checks for a new version at launch and then daily. On macOS and the Linux AppImage, click Update: it downloads the update and restarts into the new version on its own. The Windows installer, .deb and .rpm builds get a download link instead, and Microsoft Store installs update through the Store. After an update the menu bar app and the CLI follow. See [Updates](by-subject/codeburn/general/codeburn-updates.md).

## Privacy

Everything is computed locally from session files already on your disk. Device sharing is opt-in, LAN-only, and mutually authenticated. Anonymous usage statistics are optional and asked for on the first launch. See [Privacy & Telemetry](by-subject/codeburn/general/codeburn-privacy.md).
