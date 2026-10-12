# Menu Bar

Native macOS menu bar app showing your AI spend at a glance.

## Installation

One command downloads the latest `.app`, installs it into `~/Applications`, and launches it:

```
codeburn menubar
```

Re-run with `--force` to reinstall.

On Windows the same command installs the tray app: it downloads the pinned`windows-v*` release, verifies the `.msi` checksum before anything runs it, installs it with `msiexec`, and launches it. The Windows build is unsigned. It mirrors the macOS popover screen for screen, and because Windows has no menubar title, today's spend is drawn into a second tray icon that Settings can turn off (the tooltip always carries the number).

![CodeBurn menubar app showing Trend, Forecast, Pulse, Stats, and Optimize tabs with spend tracking, token charts, and optimization insights](https://codeburn.app/menubar-overview.png)

## What It Shows

The menubar icon always shows **today's spend**(so $0 is normal if you haven't used AI tools today). Click to open a popover with:

- Agent tabs and period switcher (Today, 7 Days, 30 Days, Month, All)
- Trend, Forecast, Pulse, Stats, and Plan insights - the Trend chart switches between Cost and Tokens, and the Plan tab shows Codex quota as a linear-pace projection with a run-out ETA, and a usage bar for credit-metered ChatGPT workspaces (Business, Edu, Enterprise)
- Activity and model breakdowns, with the period's top three pull requests by spend
- Skills, agents, and MCP server usage
- Optimize findings
- CSV/JSON export
- Live provider quota for Claude, Codex, Kimi, Gemini, Copilot, Antigravity, Cursor, Grok Build, Z.ai, Devin, Command Code, and ClinePass, read from the credentials those tools already wrote on this machine. Reads are read-only, the credential is never copied into CodeBurn storage, nothing is sent anywhere, and Antigravity is probed over loopback only.

Refreshes every 30 seconds while the popover is open. Closed, it backs off - the default Auto cadence refreshes about every 2 minutes, less often on battery or in Low Power Mode; set a fixed interval or Manual (refresh only on open) in Settings.

A provider that records tokens but no dollar cost stays in the agent tabs. A flat subscription, a free tier, or a model with no published price is listed at $0 recorded cost as long as it has real usage; a provider merely discovered on disk stays hidden.

## Capacity Dock

An optional floating quota rail that rests against a screen edge, with one ring per connected provider. It expands on hover into the quota windows each provider reports, drags and snaps to any of the four edges, and remembers where you put it. Size, appearance, and gauge shape are in Settings, and the size slider goes down to 60 percent.

Hovering a ring opens a glance card: the provider's logo, name, and plan, then one pill per running session with its project and branch, model, elapsed time, context used, and tokens left, dimmed once a session has been idle for more than two minutes. Below that a Today row reports what that provider burned, with input, output, and call count, and one column per quota window gives the percent used, its label, and the reset time.

On Windows the tray menu has a **Show Capacity Dock** checkbox for the same rail. It is off by default, and it needs CodeBurn 0.9.24 or newer because it reads`codeburn quota`; an older CLI gets a quiet "CLI update needed" line instead of an error. It refreshes every five minutes, and on demand when you double-click the rail.

## Quota From the CLI

The same readings are available without any app. `codeburn quota` prints a table of every provider you are signed in to on this machine and its quota windows, and`codeburn quota --format json` gives the same data machine-readable. Fourteen providers are covered: Antigravity, Claude, ClinePass, Codex, Command Code, Copilot, Cursor, Devin, Gemini, Grok, Grok Bot, Kimi, Z.ai, and ZCode. A provider you are not signed in to is reported as unavailable rather than as an error, and the command always exits 0, so a status bar or a tray can poll it safely.

## Settings

Settings is a System Settings-style window: a fixed sidebar with native search, one pane per topic, provider rows that show which quota connections are live, and an About pane whose Updates row runs the update check. The window is resizable, goes fullscreen, titles itself after the pane you are on, and recenters if it would otherwise open off-screen.

## Updates

When a new version ships, the macOS menu bar app updates in one click and restarts. It updates the CLI the way you installed it, with Homebrew or npm, read from the CLI's real path. The release is signed and notarized, and updates are pinned to the CodeBurn team's signature. On Windows the tray offers **Update**, then **Restart**; a Microsoft Store install updates through the Store instead.

## Compact Mode

Shrink the menubar item to fit text, dropping decimals (e.g. `$110` instead of `$110.20`):

```
defaults write org.agentseal.codeburn-menubar CodeBurnMenubarCompact -bool true
```

Relaunch the app to apply. To revert:

```
defaults delete org.agentseal.codeburn-menubar CodeBurnMenubarCompact
```

## Architecture

Native Swift and SwiftUI app. Lives in `mac/` in the repo. The menubar keeps a resident `codeburn serve` process warm and talks to it for each refresh instead of spawning a fresh CLI process every time, falling back to a plain`codeburn status --format menubar-json` spawn on cold start or if the resident process dies. The GNOME extension always shells out to the CLI directly. Neither shares code with the CLI, only depends on its JSON output contract.

## GNOME Extension

A GNOME Shell extension (`gnome/`) provides the same functionality on Linux. Targets GNOME Shell 45–50. Install via:

```
cd gnome && ./install.sh
```
