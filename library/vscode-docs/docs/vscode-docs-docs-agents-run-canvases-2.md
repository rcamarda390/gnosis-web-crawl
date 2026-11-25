---
title: "Use canvases with agents: Open a canvas"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/canvases.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use canvases with agents: Open a canvas."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-canvases.md
---

# Use canvases with agents

> Source: https://code.visualstudio.com/docs/agents/run/canvases.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use canvases with agents: Open a canvas.

## Open a canvas

Ask the agent to list the available canvases and open one. Include any information the canvas needs, such as the project or data it should display.

You can also open a canvas that doesn't require input without asking the agent:

| Location | Action |
|----------|--------|
| Chat input in either window | Select Add Context (+) > Canvas... to open or refocus an available canvas. |
| Chat view title bar | Select New Chat (+) > Canvas. |
| Agents window editor area | Select Add Tab (+) > Canvas. |
| Agent Customizations editor | Select Canvases, then double-click a canvas marked Ready to Open. You can also select it and press Enter, or select More Actions > Open Canvas. |

Canvas menus distinguish Running canvases whose tabs you've closed from Available canvases you can open.

In the Agents window, select Add Tab (+) > Canvas. The Discover More section of this menu contains Browse Canvases, which opens the Agent Customizations editor, and Create a Canvas, which starts the canvas creation workflow.

For a canvas marked Requires Input, ask the agent to open it and describe the information or configuration it should use.

When a canvas extension asks for permission to load privileged capabilities, such as hooks, review the request in chat. Approve only if you trust the extension and the requested capabilities.

## Interact with a canvas

A canvas opens in an editor tab and stays associated with the chat that opened it. In a separate chat window, removing the chat from the window also closes its canvas tabs. The controls and supported actions depend on the canvas extension.

* Interact directly: Use the canvas controls to inspect or change its content. For example, create a card or move it between columns on a Kanban board.
* Ask the agent to make changes: Describe what you want to update in chat. The agent can use actions exposed by the canvas to inspect or update its state.
* Return to a canvas: Use the canvas menus to reopen a running canvas whose tab you've closed.

Depending on the extension, your interactions can also update the agent session.

## Manage canvas extensions

Use the Canvases section of the Agent Customizations editor to inspect canvas sources and manage supported extensions:

1. Select your active local Copilot session and open the Agent Customizations editor.

1. Select Canvases.

1. Expand the user, workspace, plugin, or other source group, then expand an extension to see its canvases.

1. To inspect an extension's origin, use More Actions to open its source folder. For an extension owned by a plugin, select Show Plugin to view the plugin details.

1. Use the switch on a user or plugin extension to turn the extension on or off.

The switch applies to the extension, not an individual canvas. Workspace extensions can't be turned on or off from this editor.

When you turn off an extension, its last-known canvas entries might remain visible so that you can identify the extension and turn it on again. You can't open canvases from an extension that's turned off.

## Troubleshooting

| Problem | What to check |
|---------|---------------|
| A canvas menu doesn't appear | Check that setting(chat.canvases.enabled) is on, start a new Copilot session, and send a message. Install a canvas extension if none are available. For a remote host, also check setting(workbench.browser.enableRemoteProxy). |
| Canvases are only available inside a session appears | Select an active local Copilot session, then reopen the Agent Customizations editor. |
| A canvas is marked Requires Input | Ask the agent to open it and provide the required information. It can't be opened directly from the list. |
| An extension is listed but its canvases won't open | Check whether the extension is turned off. Last-known entries can remain visible after an extension is turned off. |

## Related resources

* [Sample canvas extensions](https://awesome-copilot.github.com/extensions/)
* [Work with canvas extensions in the GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/working-with-canvas-extensions)
