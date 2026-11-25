---
title: "VS Code Extension: Privacy"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/vscode
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use VS Code Extension: Privacy."
relates_to:
  - by-subject/codeburn/general/codeburn-vscode.md
---

# VS Code Extension

> Source: https://codeburn.app/docs/vscode · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use VS Code Extension: Privacy.

## Privacy

- Session logs are read locally by the bundled CLI. Your prompts, code, file names and project names never leave your machine.
- The extension has no telemetry.
- The bundled CLI makes the same few requests it makes anywhere: model prices from LiteLLM and exchange rates (for a non-USD currency), each at most once a day, and, if you use Cursor, your own usage export from cursor.com with the Cursor app's login."cursorSync": false in ~/.config/codeburn/config.jsonturns that off.
- Plan quotas are read from each provider's own API with the login already on your machine, the same requests the desktop app makes. Remove a provider fromcodeburn.quotaProviders to stop them.

## Works In

VS Code 1.82 or later, and the editors built on it: Cursor, Windsurf, Antigravity and VSCodium. The extension uses no proposed APIs.
