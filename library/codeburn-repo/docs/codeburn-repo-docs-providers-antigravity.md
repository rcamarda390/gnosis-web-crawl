---
title: "Antigravity"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/antigravity.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Antigravity."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-antigravity-2.md
---

# Antigravity

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/antigravity.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Antigravity.

Google Antigravity (CLI and IDE). CodeBurn discovers session files on disk and queries the local language-server RPC endpoint to parse them.

- Source: src/providers/antigravity.ts
- Loading: lazy via src/providers/index.ts. Lazy because the protobuf dependency is heavy.
- Test: focused helper coverage in tests/providers/antigravity.test.ts.

## Where it reads from

CodeBurn discovers Antigravity sessions from local directories on disk, then queries the live language-server process (if running) to fetch detailed trajectory generator metadata:

1. Session Discovery: It scans the following folders for .pb or .db files:
   - Antigravity CLI: %USERPROFILE%\.gemini\antigravity-cli\conversations (and implicit)
   - Antigravity App/older path: %USERPROFILE%\.gemini\antigravity\conversations. The standalone app (2.19+, language_server --standalone --subclient_type hub --app_data_dir antigravity) writes here too: new conversations as .db, older ones stay .pb.
   - Antigravity IDE: %USERPROFILE%\.gemini\antigravity-ide\conversations (and implicit). The IDE also maintains VSCode-style global state at %APPDATA%\Antigravity IDE\User\globalStorage\state.vscdb, but that DB stores trajectory metadata (titles, timestamps, workspace paths) — not token usage. Token usage data still comes from the .db conversation files.
2. Language Server RPC Query: It locates the active language-server process via ps on POSIX or Get-CimInstance Win32_Process on Windows. It extracts the port and CSRF token from the process arguments, and queries the local HTTPS RPC endpoint GetCascadeTrajectoryGeneratorMetadata to parse the session.
3. Cache Fallback: If the language server is not running, it falls back to the local results cache.

Antigravity exposes slightly different process flags across platforms:
POSIX builds have used --https_server_port and --csrf_token; Windows
builds can expose --extension_server_port and
--extension_server_csrf_token. Both space-separated and --flag=value
forms are supported. The parser identifies the target app type using the --app-data-dir flag (e.g., antigravity, antigravity-cli, or antigravity-ide).

## Where it reads from (cont. 1)

For Antigravity CLI (agy), CodeBurn can also install an opt-in status line
hook with codeburn antigravity-hook install. The hook records the CLI's
sanitized context_window.current_usage payload while agy is still alive,
without prompts or local working-directory paths. It also attempts a best-effort
RPC snapshot for full response metadata. The installed command points at a
persistent codeburn binary from PATH rather than a local build artifact, and
running codeburn antigravity-hook install again repairs older CodeBurn-owned
statusLine commands that used stale absolute paths. Remove it with `codeburn
antigravity-hook uninstall; if --force` replaced an existing statusLine
command, uninstall restores that previous command.
