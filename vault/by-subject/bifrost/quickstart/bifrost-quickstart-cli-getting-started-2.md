---
title: "Bifrost CLI: 3. Walk through the setup"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/cli/getting-started.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Bifrost CLI: 3. Walk through the setup."
relates_to: ["bifrost-quickstart-cli-getting-started", "bifrost-quickstart-cli-getting-started-3"]
---

# Bifrost CLI

> Source: https://docs.getbifrost.ai/quickstart/cli/getting-started.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Bifrost CLI: 3. Walk through the setup.

## 3. Walk through the setup

The CLI guides you through an interactive setup flow:

**Step 1 - Base URL**

Enter your Bifrost gateway URL. If you're running locally, this is typically `http://localhost:8080`.

**Step 2 - Virtual Key (optional)**

If your Bifrost gateway has [virtual key authentication](/features/governance/virtual-keys) enabled, enter your virtual key here. Otherwise, press Enter to skip.

**Step 3 - Choose a Harness**

Select which coding agent you want to launch. The CLI shows installation status and version for each:

| Harness | Binary | Provider Path | Notes |
| - | - | - | - |
| Claude Code | `claude` | `/anthropic` | MCP auto-attach, worktree support |
| Codex CLI | `codex` | `/openai` | Sets `OPENAI_BASE_URL` to `{base}/openai/v1`; model override via `--model` |
| Gemini CLI | `gemini` | `/genai` | Model override via `--model` flag |
| Opencode | `opencode` | `/openai` | Custom models configured automatically through generated OpenCode config |

If a harness isn't installed, the CLI will offer to install it via npm for you.

**Step 4 - Select a Model**

The CLI fetches available models from your Bifrost gateway and presents a searchable list. Type to filter, arrow keys to navigate:

<Tip>
  You can type any model name manually - even if it's not in the list. Just type the full model identifier and press Enter.
</Tip>

**Step 5 - Launch**

Review your configuration in the summary screen. Press Enter to launch, or use the shortcut keys to adjust any setting:

| Key | Action |
| - | - |
| `Enter` | Launch the harness |
| `u` | Change base URL |
| `v` | Change virtual key |
| `h` | Change harness |
| `m` | Change model |
| `w` | Set worktree name (Claude Code only) |
| `d` | Open Bifrost dashboard |
| `r` | Open documentation |
| `l` | Toggle harness exit logs |
| `i` | Report an issue on GitHub |
| `s` | Star the repo on GitHub |
| `q` | Quit |

The CLI then launches your agent with all the correct environment variables and configuration set automatically.

## Tabbed Session UI

After launch, Bifrost CLI keeps you inside a tabbed terminal UI instead of exiting after the first session. The bottom tab bar shows:

* The `Bifrost CLI` label and current CLI version
* One tab per running or recent agent session
* A status badge for each tab:
  * `🧠` - the visible screen is actively changing, so the agent is still working
  * `✅` - the session looks idle and ready
  * `🔔` - the PTY emitted a real terminal alert

Use `Ctrl+B` at any time to focus the tab bar. From tab mode you can:

| Key | Action |
| - | - |
| `n` | Open a new tab and launch another agent session |
| `x` | Close the current tab |
| `h` / `l` | Move left or right across tabs |
| `1`-`9` | Jump directly to a tab |
| `Esc` / `Enter` / `Ctrl+B` | Return to the active session |

<Tip>
  If you press `Ctrl+B` before launching your first session, Bifrost CLI stays open on the Home tab bar so you can create a new tab from there.
</Tip>
