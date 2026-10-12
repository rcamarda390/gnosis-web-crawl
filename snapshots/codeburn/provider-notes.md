# Provider Notes

Provider-specific behavior, quirks, and known limitations.

## Cursor

Reads token usage from its local SQLite database. Since Cursor's "Auto" mode hides the actual model used, costs are estimated using Sonnet pricing (labeled "Auto (Sonnet est.)" in the dashboard).

The Cursor view shows a **Languages** panel instead of Core Tools/Shell/MCP panels, since Cursor does not log individual tool calls. First run on a large database may take up to a minute; results are cached and subsequent runs are instant.

Cursor usage syncs from cursor.com with the Cursor app's login, so Cursor figures match your bill instead of local estimates. It runs at most about once an hour, downloads your own usage export and uploads nothing. With Cursor selected, the desktop overview, the menu bar and the tray show when it last synced. Turn it off with the **Sync Cursor usage from cursor.com** switch in Settings,`"cursorSync": false` in `~/.config/codeburn/config.json`, or `CODEBURN_CURSOR_SYNC=0`. Older history can be imported from a CSV exported at cursor.com:

```
codeburn import cursor <file.csv> --from 2026-08-27 --to 2026-09-25
codeburn import cursor --sync     # sync now
codeburn import cursor --remove   # delete imported usage
```

## Gemini CLI

Stores sessions as single JSON files with real token counts (input, output, cached, thoughts) per message. No estimation needed. Gemini reports input tokens inclusive of cached; CodeBurn subtracts cached from input before pricing to avoid double charging.

## Kiro

Stores conversations as `.chat` JSON files. Token counts are estimated from content length. The underlying model is not exposed, so sessions are labeled `kiro-auto` and costed at Sonnet rates.

## GitHub Copilot

Reads from both `~/.copilot/session-state/`(legacy CLI) and VS Code's`workspaceStorage/*/GitHub.copilot-chat/transcripts/`. The VS Code format has no explicit token counts; tokens are estimated from content length and the model is inferred from tool call ID prefixes.

Where `~/.copilot/session-store.db` covers a session, input and cache tokens are read per request with their real timestamps instead of from the shutdown rollup the CLI writes at the end. Rollups are only written after a clean exit, stamp everything on the shutdown day, and reset at compaction, so a crash could lose a whole session: on one long history the per-request rows recovered about 35% of actual Copilot spend. Reasoning tokens are no longer billed twice, being part of output already. Sessions older than the store keep the rollup path.

`codeburn plan` estimates Copilot AI credits. Only the Copilot CLI's`~/.copilot/session-store.db`rows carry GitHub's exact credit figure, so requests without one are estimated from tokens at the model's listed API rate, with 1 credit equal to $0.01, which is how GitHub bills them. The headline says so whenever anything is estimated, for example `Copilot Max: ~9800 / 20000 AI Credits (estimated; 4 of 473 requests carry GitHub's exact figure)`. A session that already carries an exact figure is never estimated on top of, so paired rows cannot double count.

Quota discovery is a read-only chain and the first hit wins:`~/.config/github-copilot/hosts.json` and `apps.json`, then`~/.copilot/config.json` and `settings.json`, then`COPILOT_GITHUB_TOKEN`, `GH_TOKEN`, and `GITHUB_TOKEN`, then `gh auth token`, then a token you paste into Settings. The Copilot CLI's own Keychain item is deliberately not read, because every read would raise the macOS access dialog. Usage tracking works either way, whether or not quota can be read.

## Hermes

Hermes writes `estimated_cost_usd = 0.0` rather than leaving it empty when its own cost status is unknown or included, which is what a flat subscription records. Only a positive recorded estimate is trusted, so that zero now falls through to the token-based calculation and flat-subscription sessions stop reporting `$0.00`. A recorded actual cost still wins, including an explicit $0.

The daily cache version moved with that fix, so the first run after upgrading re-derives settled days once and then stays cached as before.

## OpenClaw

Reads JSONL agent logs from `~/.openclaw/agents/` and also checks legacy paths (`.clawdbot`, `.moltbot`, `.moldbot`).

## KiloCode

Cline-family VS Code extension. CodeBurn reads `ui_messages.json` from each task directory and extracts token usage from `api_req_started` entries. Roo Code support was removed in 0.9.26 because the project is archived, so Roo spend no longer shows.

## Amp

Reads the local thread files of Sourcegraph's Amp. Every call is priced from the model's token rates and marked estimated; Amp's own credits are not converted. Thread files carry no working folder, so Amp sessions group under `Amp` rather than a repository, and no tool calls are captured.

## Command Code

Reads the `cmd`CLI's session transcripts and keeps the cost Command Code recorded for each call, including $0 for free models. A call without a recorded cost is priced from tokens and marked estimated. `codeburn quota` shows its 5-hour, weekly and monthly windows.

## Multiple Claude Directories

If you run Claude Code under more than one account or profile, point`CLAUDE_CONFIG_DIRS` at all of them:

```
CLAUDE_CONFIG_DIRS=~/.claude-work:~/.claude-personal codeburn
```

Sessions merge into one row per project. Use `:` on POSIX, `;` on Windows. Missing or unreadable directories are skipped.

## Projects Follow the Repository

Clones and worktrees that share a git origin are one project everywhere, and a deleted clone joins its repository by folder name. To put a folder that is not a git repository into a repository project, link it:

```
codeburn project link ~/crewroom crewroom   # folder, then the project name shown in the list
codeburn project unlink ~/crewroom
codeburn project links
```

## Adding a New Provider

Adding a provider is a single file. See `src/providers/codex.ts` for an example. New providers go through `src/providers/index.ts`. Lazy-load anything that pulls a heavy native dependency.
