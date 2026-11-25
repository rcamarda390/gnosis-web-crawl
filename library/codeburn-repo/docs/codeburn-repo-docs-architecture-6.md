---
title: "CodeBurn Architecture: Windows Menubar (windows/)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Architecture: Windows Menubar (windows/)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture-5.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture-7.md
---

# CodeBurn Architecture

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Architecture: Windows Menubar (windows/).

## Windows Menubar (windows/)

Tauri 2 app: a Rust binary (windows/src-tauri/) owning the tray and the process spawning, plus a React + TypeScript popover (windows/src/) rendered in a WebView2 window. Design tokens come from windows/tokens.json, the same file mac/ reads at build time, so both products render as one.

- src-tauri/src/lib.rs builds the tray, positions the popover against the taskbar edge, and registers the #[tauri::command] surface the frontend calls.
- src-tauri/src/cli.rs resolves and spawns the CLI. Only absolute PATH directories are searched (an empty entry from ;; would otherwise resolve against the current directory), CODEBURN_BIN is allowlisted, and Windows system tools are spawned by absolute %SystemRoot%\System32 path because CreateProcess searches the current directory first. MIN_CLI_VERSION gates the whole app; below it the popover shows a setup screen.
- src-tauri/src/plan.rs ports the Claude quota view. Like the macOS ClaudeCredentialStore, it never spends Claude's single-use refresh token; on a 401 it re-reads Claude's own credential file for a token Claude Code has already rotated.
- src-tauri/src/tray_badge.rs renders today's spend into a second tray icon, since Windows has no menubar title.
- src/App.tsx owns the payload cache, the CLI gate, and the refresh cadence, which follows popover visibility the way mac/'s RefreshCadence.swift does.

cargo test covers the PATH filter and the version gate. windows/DEVELOPMENT.md has the build, security, and release details; CI is .github/workflows/windows-menubar-ci.yml and releases go out on windows-v* tags.

The Linux (ksni) paths in the same crate are kept compiling but are experimental and unreleased; gnome/ is the shipping Linux surface.

## GNOME Extension (gnome/)

Plain JavaScript, no bundler. Targets GNOME Shell 45-50 (metadata.json).

- extension.js is the entry point. On enable() it constructs a CodeBurnIndicator and adds it to the panel.
- indicator.js is the popover. It owns the period selector, the insight tabs, and the provider filter.
- dataClient.js wraps Gio.Subprocess to call the CLI. It validates argv against the same allowlist pattern as the macOS client and augments PATH with ~/.local/bin, ~/.npm-global/bin, ~/.volta/bin, ~/.bun/bin, ~/.cargo/bin, ~/.asdf/shims, and a few others. Results are cached for 300 seconds.
- prefs.js is the settings dialog backed by schemas/org.gnome.shell.extensions.codeburn.gschema.xml.
- install.sh copies the extension into ~/.local/share/gnome-shell/extensions/.

## Build (scripts/, tsup.config.ts)

npm run build is two steps:

1. node scripts/bundle-litellm.mjs fetches the latest litellm pricing JSON and writes src/data/litellm-snapshot.json. The bundle script keeps a manual override for MiniMax variants. Direct (un-prefixed) entries win over prefixed ones. The result is checked in so the build is reproducible.
2. tsup reads tsup.config.ts and emits a single ESM bundle at dist/cli.js with a Node shebang banner. No source maps in publish builds; sourcemaps on for development.

The prepublishOnly hook in package.json runs npm run build so npm publish always ships fresh code.
