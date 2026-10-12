# GNOME Extension

CodeBurn in your GNOME Shell panel on Linux.

## Requirements

- GNOME Shell 45-50
- CodeBurn CLI installed and in PATH

## Installation

```
cd gnome
./install.sh
```

This copies the extension into `~/.local/share/gnome-shell/extensions/`.

## What It Shows

Same as the macOS menu bar: a panel indicator showing today's spend with a popover containing period switcher, insight tabs, provider filter, activity and model breakdowns.

## How It Works

Plain JavaScript, no bundler. The extension calls `codeburn status --format menubar-json`via `Gio.Subprocess` and parses the JSON. Results are cached for 300 seconds.

The extension validates argv against the same allowlist pattern as the macOS client and augments PATH with common binary locations:

- `~/.local/bin`
- `~/.npm-global/bin`
- `~/.volta/bin`
- `~/.bun/bin`
- `~/.cargo/bin`
- `~/.asdf/shims`

## Settings

Settings dialog backed by `schemas/org.gnome.shell.extensions.codeburn.gschema.xml`, accessible via `prefs.js`.
