---
title: "Aperture CLI: YOLO mode"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture CLI: YOLO mode."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-7.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-9.md
---

# Aperture CLI

> Source: https://tailscale.com/docs/aperture/cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture CLI: YOLO mode.

## YOLO mode

YOLO mode appends skip-permissions flags when launching agents. When enabled, agents run without asking for confirmation before executing commands or making changes.

The following agents support YOLO mode flags:

| Agent        | Flag                                         |
| ------------ | -------------------------------------------- |
| Claude Code  | --dangerously-skip-permissions             |
| Gemini CLI   | --yolo                                     |
| OpenAI Codex | --dangerously-bypass-approvals-and-sandbox |
| Oh My Pi     | --auto-approve                             |
| Hermes Agent | --yolo                                     |

The Aperture CLI does not set YOLO mode flags for Pi, OpenCode, GitHub Copilot, or Claude Cowork.

To toggle YOLO mode:

1. Select YOLO mode from the settings menu.
2. Toggle the setting on or off.

The setting persists across sessions.

> Warning:
>
> YOLO mode grants agents broad permissions to execute commands and modify files without confirmation.

## Install and uninstall agents

To install a coding agent:

1. Press i from the main menu.
2. Select the agent to install.
3. Review the install command and press y to run it in the current terminal.
4. When installation finishes, the Aperture CLI checks for the agent binary and refreshes the menu. For Claude Cowork, complete the desktop installation from the download page that opens in your browser.

To uninstall an agent:

1. Open settings and select Uninstall.
2. Select the agent to remove.
3. Confirm with y.

The uninstall action depends on the agent:

| Agent          | Uninstall action                                                                                                  |
| -------------- | ----------------------------------------------------------------------------------------------------------------- |
| Claude Code    | Removes ~/.local/bin/claude and ~/.local/share/claude.                                                        |
| Gemini CLI     | Runs npm uninstall -g @google/gemini-cli.                                                                       |
| GitHub Copilot | Runs npm uninstall -g @github/copilot.                                                                          |
| OpenCode       | Runs opencode uninstall --force and removes ~/.opencode/bin.                                                  |
| OpenAI Codex   | On macOS and Linux, removes a detected standalone installation. Otherwise, runs npm uninstall -g @openai/codex. |
| Claude Cowork  | Prompts you to uninstall Claude through your operating system's app manager.                                      |
| Pi             | Runs npm uninstall -g @earendil-works/pi-coding-agent.                                                          |
| Oh My Pi       | Runs bun uninstall -g @oh-my-pi/pi-coding-agent.                                                                |
| Hermes Agent   | Runs hermes uninstall --yes.                                                                                    |
