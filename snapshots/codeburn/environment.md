# Environment Variables

Override default data directories and cache paths.

## Core

| Variable | Default | Description |
| --- | --- | --- |
| `CODEBURN_CACHE_DIR` | `~/.cache/codeburn` | Override cache directory for parsed results and pricing data |
| `CODEBURN_TZ` | system timezone | IANA timezone for date grouping, used when `--timezone` isn't passed |
| `CODEBURN_VERBOSE` | unset (off) | Print warnings to stderr on read failures and skipped files; also set by `--verbose` |
| `CODEBURN_DASH_DIR` | bundled `dist/dash` | Override the built web-dashboard directory used by `codeburn web` |
| `CODEBURN_BIN` | auto-detected | Absolute path to the CodeBurn CLI binary the desktop app should run (the menu bar app honors it only in dev builds with `CODEBURN_ALLOW_DEV_BIN=1`) |
| `CODEBURN_CURSOR_MAX_BUBBLES` | `250000` | Cap on how many Cursor chat bubbles are parsed per workspace |
| `CODEBURN_MUX_DIR` | `~/.mux` | Override the mux data directory (same as `MUX_ROOT`) |
| `CODEBURN_OPENCLAUDE_DIR` | `~/.openclaude` | Override the OpenClaude data directory |
| `CODEBURN_DESKTOP_SESSIONS_DIR` | platform default | Override the Claude Desktop app sessions directory |

## Provider Data Directories

| Variable | Default | Description |
| --- | --- | --- |
| `CLAUDE_CONFIG_DIR` | `~/.claude` | Override Claude Code data directory |
| `CLAUDE_CONFIG_DIRS` |  | OS-delimited list of Claude directories to scan together. Sessions merge per project. Overrides `CLAUDE_CONFIG_DIR`. |
| `CODEX_HOME` | `~/.codex` | Override Codex data directory |
| `FACTORY_DIR` | `~/.factory` | Override Droid data directory |
| `QWEN_DATA_DIR` | `~/.qwen/projects` | Override Qwen data directory |
| `CLINE_DIR` | `~/.cline` | Override Cline CLI root directory |
| `CLINE_DATA_DIR` | `<CLINE_DIR>/data` | Override Cline CLI data directory |
| `CLINE_SESSION_DATA_DIR` | `<CLINE_DATA_DIR>/sessions` | Override Cline CLI session directory |
| `CODEBUFF_DATA_DIR` | `~/.config/manicode` | Override Codebuff data directory |
| `CODEWHALE_HOME` | `~/.codewhale` (falls back to `~/.deepseek`) | Override CodeWhale/DeepSeek sessions home |
| `CRUSH_GLOBAL_DATA` | `~/.local/share/crush` (`%LOCALAPPDATA%\crush` on Windows) | Override Crush global data directory |
| `GOOSE_PATH_ROOT` | `~/.local/share/goose` (platform default elsewhere) | Override the Goose data root |
| `GROK_HOME` | `~/.grok` | Override Grok CLI home directory |
| `HERMES_HOME` | `~/.hermes` | Override Hermes home directory |
| `KIMI_CODE_HOME` | `~/.kimi-code` | Override Kimi Code home directory |
| `KIMI_SHARE_DIR` | `~/.kimi` | Override Kimi share directory |
| `KIRO_HOME` | `~/.kiro` | Override Kiro home directory |
| `LINGTAI_HOME` | `~/.lingtai` | Override LingTai TUI session-data home |
| `LINGTAI_TUI_HOME` | `~/.lingtai` | Alias for `LINGTAI_HOME` |
| `LINGTAI_TUI_GLOBAL_DIR` | `~/.lingtai-tui` | Override LingTai TUI global config directory |
| `MUX_ROOT` | `~/.mux` | Override the mux data directory (same as `CODEBURN_MUX_DIR`) |
| `OPENCODE_DATA_DIR` | `~/.local/share/opencode` | Override OpenCode (or a compatible fork's) data directory |
| `OPENCODE_DB_PREFIX` | `opencode` | Override the OpenCode sqlite filename prefix |
| `QUICKWORK_HOME` | `~/.quickwork` | Override QuickDesk home directory |
| `VIBE_HOME` | `~/.vibe` | Override Mistral Vibe home directory |
| `WARP_DB_PATH` | platform default Warp sqlite path | Override the Warp terminal sqlite database path |
| `ZS_DATA_DIR` | `~/.local/share/zerostack` (`~/Library/Application Support/zerostack` on macOS) | Override ZeroStack data directory |

## Multiple Claude Directories

Use `:` as the separator on macOS/Linux, `;` on Windows:

```
# macOS / Linux
CLAUDE_CONFIG_DIRS=~/.claude-work:~/.claude-personal codeburn

# Windows
set CLAUDE_CONFIG_DIRS=%USERPROFILE%\.claude-work;%USERPROFILE%\.claude-personal
codeburn
```

Missing or unreadable directories in the list are silently skipped.

## Integrations

GitHub Copilot data sources, for overriding auto-detected VS Code / JetBrains locations.

| Variable | Default | Description |
| --- | --- | --- |
| `CODEBURN_COPILOT_SESSION_STATE_DIR` | `~/.copilot/session-state` | Override the Copilot CLI session-state directory |
| `CODEBURN_COPILOT_OTEL_DB` | platform default VS Code global storage path | Override the `agent-traces.db` path |
| `CODEBURN_COPILOT_DISABLE_OTEL` | unset (OTel enabled) | Set to `1` to skip OTel entirely and use only JSONL session data |
| `CODEBURN_COPILOT_WS_STORAGE_DIR` | platform default VS Code `workspaceStorage` dir | Override the VS Code workspaceStorage directory |
| `CODEBURN_COPILOT_GLOBAL_STORAGE_DIR` | platform default VS Code `globalStorage` dir | Override the VS Code globalStorage directory |
| `CODEBURN_COPILOT_JETBRAINS_DIR` | `$XDG_CONFIG_HOME/github-copilot` (platform default elsewhere) | Override the JetBrains `github-copilot` config root |
