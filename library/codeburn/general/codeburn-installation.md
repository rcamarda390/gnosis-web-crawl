---
title: "Installation"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/installation
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Installation."
relates_to:
---

# Installation

> Source: https://codeburn.app/docs/installation · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Installation.

Multiple ways to install CodeBurn on macOS, Linux, and Windows.

## Desktop app

On Windows, install the signed app from the Microsoft Store. The Store also delivers future updates automatically.

Get it from Microsoft: https://apps.microsoft.com/detail/9P0R4ZL5XMB8

## VS Code extension

Install CodeBurn from the [Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=codeburn.codeburn) in VS Code, or from [Open VSX](https://open-vsx.org/extension/codeburn/codeburn) in Cursor, Windsurf, Antigravity and VSCodium. The CLI ships inside the extension. See [VS Code Extension](by-subject/codeburn/general/codeburn-vscode.md).

## npm (recommended)

```
npm install -g codeburn
```

## Homebrew

```
brew tap getagentseal/codeburn
brew install codeburn
```

## Run Without Installing

Use any of these to run CodeBurn directly without a global install:

```
npx codeburn
bunx codeburn
dx codeburn
```

## Requirements

- Node.js 22.13+ (check with node --version)
- At least one supported AI coding tool with session data on disk
- For Cursor and OpenCode support, better-sqlite3 is installed automatically as an optional dependency

## Verify Installation

```
codeburn --version
codeburn status
```

If codeburn is not found after install, make sure your npm global bin directory is in your PATH.

## Updating

```
codeburn update          # the CLI, the menu bar app and the desktop app
# or
npm update -g codeburn
# or
brew upgrade codeburn
```

The desktop app updates in one click on macOS and the Linux AppImage, and Microsoft Store installs on Windows update automatically. The macOS menu bar app and the Windows tray also update in one click from their own update prompt. See [Desktop App](by-subject/codeburn/general/codeburn-desktop.md) and [Menu Bar](by-subject/codeburn/general/codeburn-menubar.md). [Updates](by-subject/codeburn/general/codeburn-updates.md) covers every option.

The first run after updating to 0.9.26 re-reads your history once, so it can take longer than usual. Totals for past days can change, because that release re-derives settled days with its pricing fixes.
