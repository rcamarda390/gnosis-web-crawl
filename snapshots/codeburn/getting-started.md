# Getting Started

Install CodeBurn and run your first report in under a minute.

## Requirements

- Node.js 22.13 or newer
- At least one supported AI coding tool with session data on disk
- For Cursor and OpenCode support, `better-sqlite3` is installed automatically as an optional dependency

## Install

### npm (recommended)

```
npm install -g codeburn
```

### Homebrew

```
brew tap getagentseal/codeburn
brew install codeburn
```

### Run without installing

```
npx codeburn
bunx codeburn
dx codeburn
```

## First Run

After installing, just run `codeburn` with no arguments. It auto-detects your AI tools and opens the interactive dashboard on Today, falling back to the last 7 days when today is still empty. A period you pass yourself is always honored.

```
codeburn
```

If multiple providers are detected, press `p` in the dashboard to toggle between them.

## Keyboard Shortcuts

| Key | Action |
| --- | --- |
| `1`–`6` | Switch time period (Today, 7d, 30d, Month, 6m, Lifetime) |
| `p` | Toggle provider |
| `c` | Open model comparison |
| `o` | Open optimize findings |
| `b` | Go back |
| `q` | Quit |
