# Desktop App

Everything CodeBurn knows about your AI spend, in a native window. No terminal, no Node install.

![CodeBurn Desktop Overview: spend hero, per-provider chart, workflow card, and model efficiency for the selected period](https://codeburn.app/app-overview.jpg)

## Installation

The app ships its own copy of the CodeBurn engine, so **nothing else needs to be installed**: no Node, no CLI. It reads the same session files and shares the same local cache as the CLI and menu bar, so all three always agree.

- **macOS**: [Apple Silicon .dmg](https://codeburn.app/download/mac-arm64) or [Intel .dmg](https://codeburn.app/download/mac-x64). Both builds are **signed and notarized by Apple (Developer ID)**, so they open with no security warning.
- **Windows**: install from the [Microsoft Store](https://apps.microsoft.com/detail/9P0R4ZL5XMB8). Store installs are signed by Microsoft and update automatically. Prefer no Store? Download the [installer (.exe)](https://codeburn.app/download/windows-exe) directly. It is not signed, so SmartScreen asks once, and it does not update itself. The package carries the tray app too, and the desktop app owns its Menu bar and Capacity Dock switches. The [Capacity Dock](https://codeburn.app/docs/menubar) is the edge-docked quota rail the macOS menu bar has: turn it on from the tray menu, where it is off by default and needs CodeBurn 0.9.24 or newer. Plugins are listed as coming soon on Windows.
- **Linux**: [.deb](https://codeburn.app/download/linux-deb) (recommended: installs into the app menu), [.rpm](https://codeburn.app/download/linux-rpm), or [AppImage](https://codeburn.app/download/linux-appimage).

All artifacts for the current version are on the [GitHub release page](https://github.com/getagentseal/codeburn/releases).

## The Nine Sections

- **Overview**: the period's spend hero with per-provider and per-model breakdowns, cache hit rate, the workflow card (correction rate, time-to-first-edit, pricing coverage, most-reworked files), and model efficiency.
- **Sessions**: every session with its captured title, project, models, and cost, so you find work by what it was about rather than by an id. Subagent sessions fold into their parent's row, and a Claude Code session opens a [why it cost](https://codeburn.app/docs/sessions) view.
- **Pull requests**: spend attributed per pull request at turn granularity: which PRs your AI budget actually went into, with per-category breakdowns and the models that did the work, plus how each PR went. See [below](https://codeburn.app/docs/desktop#pull-requests).
- **Spend**: daily spend by model, a cost flow from models to projects, the hour-of-day × weekday _spend punchcard_, and per-project session detail.
- **Optimize**: token-waste findings with exact fixes, from cache bloat to low read-edit ratios, with realized-savings tracking for applied fixes.
- **Models**: per-model tokens and cost, optionally split by task type.
- **Compare**: two models side by side on cost per edit, one-shot rate, and retry behaviour over your own real usage.
- **Plans**: subscription budgets and overage tracking, including live quota for Claude, Codex, Gemini, Copilot, Antigravity, Kimi, ZCode and Grok Bot. Quota is read from credentials those tools already wrote on this machine: no logins, no cookies, nothing written back. Where a provider publishes no quota endpoint, the row is an API-equivalent budget rather than a live provider window, and says so. See [Quotas](https://codeburn.app/docs/quotas).
- **Settings**: default period, display currency, refresh cadence, daily budget alerts, device sharing, privacy controls, and a per-provider toggle for live quota. A provider you switch off is never read and never contacted.

![CodeBurn Desktop Spend section: daily spend by model, model-to-project cost flow, and the hour-of-day spend punchcard](https://codeburn.app/app-spend.jpg)

## Pull Requests

Each pull request card says how the work went, from local session data only: status, one shot or follow-up rounds, review runs, cost by phase, a timeline and the runs behind it. CodeBurn never calls GitHub. See [Sessions & Pull Requests](https://codeburn.app/docs/sessions#pull-requests) for every field and how pull requests are detected.

## Estimated Figures

A dollar figure priced from estimated tokens, rather than from tokens or a cost the tool recorded, carries a `~`, for example `~$2,655.00`, once estimates are at least 1% of the figure. See [Estimated Costs](https://codeburn.app/docs/estimated-costs).

## Keyboard Shortcuts

`⌘1`–`⌘8` switch sections, `⌘,` opens Settings, and`⌘R` refreshes (Ctrl on Windows and Linux - the app adapts its keycaps to the platform).

## Periods, Devices, and Currency

- **Periods**: Today, 7D, 30D, Month, 6M, and a true **Lifetime** view over your full history, plus a custom date-range picker.
- **Combined scope**: pair your other machines (mutual-TLS, LAN only), then flip the Local/Combined toggle in Settings to aggregate them into the Overview hero; an unreachable peer is marked rather than silently dropped.
- **Currency**: display any currency; underlying figures stay exact USD.

## Performance

The app keeps a resident `codeburn serve`child process warm in the background instead of spawning the CLI per panel, so switching panels and periods answers in milliseconds even on multi-gigabyte session histories: the parsed session cache stays warm in memory, and filesystem watches over every provider's discovery roots let a no-change fetch skip the scan entirely. Cold start or any serve failure all fall back to the exact spawn-per-request behavior transparently.

A cold cache no longer holds the first paint hostage. The app answers from the files that can hold data for the period you are looking at, then indexes the rest behind that answer: on a 21,000-file history the first numbers land in about 7 seconds instead of 31, with an _indexing history_ banner until the totals cover everything. Nothing is marked complete before it is parsed, so a run interrupted mid-index simply finishes the job next launch.

## Updates

The app checks for a new version at launch and then daily. On macOS and the Linux AppImage, click **Update**: it downloads the update and restarts into the new version on its own. The Windows installer, .deb and .rpm builds get a download link instead, and Microsoft Store installs update through the Store. After an update the menu bar app and the CLI follow. See [Updates](https://codeburn.app/docs/updates).

## Privacy

Everything is computed locally from session files already on your disk. Device sharing is opt-in, LAN-only, and mutually authenticated. Anonymous usage statistics are optional and asked for on the first launch. See [Privacy & Telemetry](https://codeburn.app/docs/privacy).
