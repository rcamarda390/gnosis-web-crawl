---
title: "Use tools with agents: Turn on computer use"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use tools with agents: Turn on computer use."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools-6.md
---

# Use tools with agents

> Source: https://code.visualstudio.com/docs/agents/run/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use tools with agents: Turn on computer use.

## Turn on computer use

Computer use is off by default. To use it:

1. Turn on setting(chat.agentHost.computerUse.enabled) in Settings, and restart VS Code.

1. Start a new local Copilot chat in the Chat view or Agents window. The plugin downloads automatically on first use.

1. Run /computer on in the chat, or ask the agent to perform a task in a desktop application and follow the activation prompt.

1. On macOS, select Set Up Computer Use in the chat card and follow the prompts to grant the required system permissions. Review application-access requests when prompted.

> [!IMPORTANT]
> Activation persists across chats and also applies to Copilot CLI on the same computer.

## Turn off computer use

Run /computer off in a Copilot chat to turn off computer use, including for Copilot CLI on the same computer.

To stop offering the integration in VS Code, turn off setting(chat.agentHost.computerUse.enabled) and restart.

## Troubleshoot computer use

* Computer use isn't offered: Check the supported platform and harness, confirm that the setting is on, and restart before starting a new chat. On first use, allow time for the plugin to download.
* The agent doesn't ask to turn it on: The activation prompt isn't shown in Autopilot or chats with automatic replies. Run /computer on yourself. Use the command if you previously selected Not Now, which suppresses further activation prompts in that chat.
* The macOS setup dialog closes before you finish: Finish granting permissions in System Settings, then ask the agent to retry the task.

## Local harness compatibility

The Local harness is deprecated feature(local-harness). The following controls support existing Local workflows and differ from the Copilot instructions above. See [Move to Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md) when migrating.

## Select tools for a Local request

1. In the Chat view, select the Local harness and then Agent from the agent picker.
1. Select Configure Tools.

Screenshot showing the Chat view, highlighting the Configure Tools button in the chat input.

1. Select or deselect the tools available for the request.

Local tools can also be selected through a [prompt file](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files.md) or [custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md). See the [tool list priority order](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md).

## Edit tool parameters

Local harness and extension tool confirmations can support editing parameters before execution. If the confirmation provides editable fields, expand the tool details, change the parameters, and select Allow. If the fields are read-only, skip the call and ask the agent to correct it.

## Integrated-terminal controls

The integrated terminal tool runs commands in a VS Code terminal. Select Show Output (>) beside a command to inspect its output in chat, or Show Terminal to open the full terminal.

Screenshot showing terminal command output in chat.

Use the experimental setting(chat.tools.terminal.outputLocation) setting to choose whether output appears in chat or the terminal. Turn off setting(chat.tools.terminal.outputReflow) if you need to preserve the terminal's column layout in chat previews rather than wrap long lines.

#### Continue terminal commands in background

For a long-running command, select Continue in Background when the button appears. The agent can continue with other work and check the command's output later.

The agent can also start a command in the background or set a timeout for waiting. setting(chat.tools.terminal.enforceTimeoutFromModel) controls whether to honor that timeout. Reaching it returns the output collected so far rather than waiting for completion.

Background terminals that you haven't revealed are cleaned up when their command finishes. To keep one open for inspection, select Show in the tool invocation header. Its output remains in chat even if the terminal is cleaned up.
