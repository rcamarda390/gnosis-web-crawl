---
title: "Bifrost CLI: Configuration"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/cli/getting-started.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Bifrost CLI: Configuration."
relates_to: ["bifrost-quickstart-cli-getting-started", "bifrost-quickstart-cli-getting-started-2", "bifrost-quickstart-cli-getting-started-4"]
---

# Bifrost CLI

> Source: https://docs.getbifrost.ai/quickstart/cli/getting-started.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Bifrost CLI: Configuration.

## Configuration

### Config File

The CLI stores its configuration at `~/.bifrost/config.json`. This file is created automatically on first run and updated when you change settings through the TUI.

```json theme={null}
{
  "base_url": "http://localhost:8080",
  "default_harness": "claude",
  "default_model": "anthropic/claude-sonnet-4-5-20250929"
}
```

| Field | Description |
| - | - |
| `base_url` | Your Bifrost gateway URL |
| `default_harness` | Last used harness ID (`claude`, `codex`, `gemini`, `opencode`) |
| `default_model` | Last used model identifier |

<Warning>
  Never put your virtual key in the config file. The CLI stores virtual keys securely in your OS keyring (macOS Keychain, Windows Credential Manager, or Linux Secret Service).
</Warning>

### CLI Flags

```bash theme={null}
npx -y @maximhq/bifrost-cli [flags]
```

| Flag | Description |
| - | - |
| `-config <path>` | Path to a custom `config.json` file |
| `-no-resume` | Skip resume flow and open fresh setup |
| `-worktree <name>` | Create a git worktree for the session (Claude Code only) |

### Using a Custom Config Path

Point the CLI to a project-specific config:

```bash theme={null}
npx -y @maximhq/bifrost-cli -config ./my-project/bifrost.json
```

This is useful when working across multiple Bifrost gateways or projects with different configurations.

## Switching Harnesses and Models

The CLI handles all environment variables, API keys, and provider-specific configuration automatically - you never need to set them yourself. To change your setup, use the shortcut keys from the summary screen:

| Key | Action |
| - | - |
| `h` | Switch to a different harness (Claude Code, Codex, Gemini CLI, Opencode) |
| `m` | Pick a different model from the gateway's available models |
| `u` | Change the Bifrost gateway URL |
| `v` | Update your virtual key |
| `w` | Set worktree name (Claude Code only) |
| `d` | Open the Bifrost dashboard in your browser |
| `r` | Open the CLI documentation |
| `l` | Toggle harness exit logs |
| `i` | Report an issue on GitHub |
| `s` | Star the repo on GitHub |
| `Enter` | Launch with current settings |
| `q` | Quit |

When you switch harnesses, the CLI reconfigures everything for the new agent - base URLs, API keys, model flags, and any agent-specific setup. You can switch as many times as you like before launching.

<Tip>
  After a session ends, the CLI returns to the summary screen with your previous configuration intact. Press `h` to switch agents or `m` to try a different model, then `Enter` to re-launch.
</Tip>

### Opencode Notes

Bifrost CLI applies two OpenCode-specific behaviors automatically:

* **Custom model selection**: when you pick a model in Bifrost CLI, OpenCode is launched with the correct provider-qualified model reference and a generated OpenCode runtime config.
* **Theme handling**: if your OpenCode `tui.json` already defines a theme, Bifrost preserves it. If not, Bifrost supplies the adaptive `system` theme so OpenCode does not fall back to its default dark-only appearance.

## Session Flow

The CLI is designed for iterative development sessions:

1. **Launch** - Select your agent and model, press Enter
2. **Work** - Use your agent as normal, all traffic routes through Bifrost
3. **Switch** - Press `Ctrl+B` any time to open the tab bar and jump to another session or start a new one
4. **Return** - When an agent exits (or you quit it), the CLI returns to the chooser with your previous configuration intact
5. **Re-launch** - Change model, switch harness, or re-launch the same setup instantly

Your last selections are remembered across sessions. The next time you run `bifrost`, you'll see the summary screen with your previous configuration ready to go. Press Enter to re-launch immediately, or adjust any setting.

## Worktree Support

<Note>
  Worktree support is currently available for **Claude Code** only.
</Note>

Launch Claude Code in an isolated git worktree for parallel development:

```bash theme={null}
npx -y @maximhq/bifrost-cli -worktree feature-branch
```

Or select worktree mode from the TUI during the setup flow. The CLI passes the `--worktree` flag to Claude Code automatically.
