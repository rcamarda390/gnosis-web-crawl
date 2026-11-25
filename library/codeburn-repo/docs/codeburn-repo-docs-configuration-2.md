---
title: "Configuration: Environment variables"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/configuration.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Configuration: Environment variables."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-configuration.md
---

# Configuration

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/configuration.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Configuration: Environment variables.

## Environment variables

Override data directories and paths.

| Variable | Description |
|----------|-------------|
| CLAUDE_CONFIG_DIR | Override Claude Code data directory (default: ~/.claude) |
| CLAUDE_CONFIG_DIRS | OS-delimited list of Claude data directories to scan together (e.g. ~/.claude-work:~/.claude-personal). Sessions merge into one row per project. Overrides CLAUDE_CONFIG_DIR when set. |
| CODEX_HOME | Override Codex data directory (default: ~/.codex) |
| CODEBUFF_DATA_DIR | Override Codebuff data directory (default: ~/.config/manicode) |
| CODEWHALE_HOME | Override the exact CodeWhale home directory; sessions are read from <CODEWHALE_HOME>/sessions |
| FACTORY_DIR | Override Droid data directory (default: ~/.factory) |
| KIMI_SHARE_DIR | Override Kimi Code CLI share directory (default: ~/.kimi) |
| KIMI_MODEL_NAME | Override Kimi model name when Kimi sessions do not record the model |
| LINGTAI_HOME | Override LingTai data directory (default: ~/.lingtai) |
| LINGTAI_TUI_HOME | Alternate override for LingTai data directory; LINGTAI_HOME takes precedence |
| LINGTAI_TUI_GLOBAL_DIR | Override LingTai TUI global directory used for project registry discovery (default: ~/.lingtai-tui) |
| OPENCODE_DATA_DIR | Override the OpenCode-compatible data directory (default: $XDG_DATA_HOME/opencode or ~/.local/share/opencode). Point at a renamed/forked build, e.g. ~/.local/share/mimicode. Exact directory; no opencode suffix is appended. |
| OPENCODE_DB_PREFIX | Override the SQLite DB filename prefix for OpenCode discovery (default: opencode, matching opencode*.db); e.g. mimicode discovers mimicode*.db. SQLite storage only. |
| QWEN_DATA_DIR | Override Qwen data directory (default: ~/.qwen/projects) |
| VIBE_HOME | Override Mistral Vibe home directory (default: ~/.vibe) |
| WARP_DB_PATH | Override Warp database path (default: Warp Stable, then Warp Preview) |
