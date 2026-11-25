---
title: "Updates"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/updates
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Updates."
relates_to:
---

# Updates

> Source: https://codeburn.app/docs/updates · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Updates.

One command for the CLI, the menu bar app and the desktop app, and an update button in each app.

## codeburn update

```
codeburn update              # update everything that is out of date
codeburn update --check      # report what is out of date, change nothing
codeburn update --cli        # only the global codeburn command
codeburn update --menubar    # only the macOS menu bar app
codeburn update --desktop    # only the desktop app
codeburn update --json       # one JSON object per line
```

| Flag | Description |
| --- | --- |
| --check | Report what is out of date. Nothing is changed. |
| --cli | The global codeburn command, through npm or Homebrew |
| --menubar | The macOS menu bar app, to this CLI's version |
| --desktop | The desktop app, by handing off to its own updater |
| --all | Every component. This is the default when no component is named. |
| --local | With --check: no network, compare against this CLI's version |
| --json | One JSON object per line on stdout: a step per component, then a result |

### What each component does

- CLI: updated with the tool that installed it: npm, Homebrew, pnpm, bun or Volta. A Homebrew install waits until the formula has the new version. A copy bundled inside another app (the desktop app, the VS Code extension, or npx) is skipped, because it updates with that app.
- Menu bar: macOS only. It is updated to the version of the CLI that runs the command. On Windows the tray updates itself or is updated by the desktop app.
- Desktop: on macOS, CodeBurn opens the app, which downloads the update and restarts. On Windows it opens the app, and you update it from its banner. Microsoft Store installs are skipped, because the Store keeps them up to date. On Linux the desktop app is updated by its package manager or by the AppImage itself.

Only one update runs at a time. A second run while one is going reports busy. When a step cannot finish, it prints the command to run by hand.

## Desktop app

The app checks for a new version at launch and then once a day. When one is out, a banner says "Update available: CodeBurn X".

- macOS and the Linux AppImage: click Update. The banner shows "Downloading update", then "Restarting", and the app restarts into the new version on its own. Nothing downloads until you click.
- Windows installer, .deb and .rpm: the banner has a Download link to the release instead.
- Microsoft Store: the Store updates the app. It gets no update offer from GitHub.

### Companions follow

The menu bar app and the global CLI follow the desktop app. Each launch reads their installed versions from disk, with no network. Right after the desktop app was updated, anything older is updated at once. Otherwise a banner says, for example, "The menu bar app and CLI are older than CodeBurn X." with an Update button. This also happens when you replace the app by hand. If a step fails, the banner says which one and shows the command to run.

## macOS menu bar

An Update pill appears in the menu bar app when a release is out. It checks every six hours. Clicking it updates the CLI, the menu bar and, when it is installed, the desktop app, through codeburn update. While it runs, the pill says what it is updating. A setting can post a notification when a new release is out.

## Windows tray

The tray shows an update pill in its header. It checks at most every two days. A signed build downloads and verifies the update, then Restart to Update installs it. Otherwise the pill opens the release page. Inside the Microsoft Store package, the Store installs updates. The tray also updates the global CLI through codeburn update.

## Updating by hand

```
npm install -g codeburn@latest   # npm
brew upgrade codeburn            # Homebrew
codeburn menubar --force         # reinstall the menu bar app
```

For the desktop app, download the new version from the [download page](https://codeburn.app/download) and replace the app. On its next launch it brings the menu bar app and the CLI up to date as described above.
