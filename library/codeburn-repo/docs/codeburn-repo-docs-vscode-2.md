---
title: "VS Code extension: Building and testing"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/vscode.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use VS Code extension: Building and testing."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-vscode.md
---

# VS Code extension

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/vscode.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use VS Code extension: Building and testing.

## Building and testing

```
npm ci && (cd app && npm ci) && (cd vscode && npm ci)
npm run package:vscode          # dist/, cli/, then vscode/codeburn-<version>.vsix
cd vscode && npm test           # unit tests
cd vscode && npm run test:smoke # a real VS Code against a fixture home
```

test:smoke downloads VS Code stable (CI runs it under xvfb-run). On macOS, CODEBURN_SMOKE_APP="/Applications/Visual Studio Code.app" npm run test:smoke uses an installed editor instead, launched hidden as a separate instance. It checks activation, every command, the CLI's numbers through Copy Summary (all projects and the workspace scope against the CLI's own output), and the dashboard's scope switch.

## Forks

The extension uses no proposed APIs and declares engines.vscode: ^1.82.0, so it installs in VS Code, Cursor, Windsurf, Antigravity and VSCodium, and can be published to Open VSX. Cursor and Antigravity were checked for their Node and node:sqlite above; Windsurf and VSCodium were not available to test.
