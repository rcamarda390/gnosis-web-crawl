---
title: "Run and manage remote agent sessions: Preview a remote web app"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run and manage remote agent sessions: Preview a remote web app."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-10.md
---

# Run and manage remote agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run and manage remote agent sessions: Preview a remote web app.

## Preview a remote web app

feature(integrated-browser-remote)

In the installed Agents window, use the integrated browser to preview a web app running on a supported session host without forwarding its port. Enable setting(workbench.browser.enableRemoteProxy), leave setting(workbench.browser.dataStorage) at default, and open the app's original localhost URL. Check that the remote indicator in the address bar identifies the intended host.

You can also [preview remote HTML files directly](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md) without starting a web server.

Select Share with Agent to let the agent interact with your page, or ask it to open the app and validate a user flow. See [browsing through a remote agent host](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md) for supported hosts, storage behavior, and connection troubleshooting.

<a name="delegate-work-to-remote-agent-hosts-experimental"></a>

## Delegate tasks to remote machines (Experimental)

Ask an agent in the installed Agents window to run work on another connected machine, such as testing a project on a different operating system. This starts remote work rather than resuming a session from the sessions list.

The originating chat must run on an [Agent Host](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md), and the connected target must advertise remote delegation support. Other chat providers aren't supported.

Turn on setting(chat.remoteSessions.tools.enabled) and setting(chat.remoteAgentHostsEnabled), and connect the machines that the agent can use. You don't need to select the target machine in the workspace picker.

For example:

```prompt
Run the tests in <remote-project-path> on the connected Windows host <host-name>.
Use the existing folder and send the results back to this chat when you finish.
```

The agent can discover connected hosts, start remote sessions, inspect their status, and send follow-up messages. You can name a host or ask the agent to choose one that matches requirements such as operating system, memory, CPU count, or model. If no connected host meets the criteria, the tool reports an error.

For repository work, specify an existing trusted folder on the target machine, either directly or in a new Git worktree. The tools don't clone or copy the coordinating session's workspace to the remote machine. If you don't specify a workspace, the remote session starts without one.

Normal approval requirements still apply to delegated work and messages. Review the selected host, folder, and worktree before you approve a tool call, especially when the agent uses automatic placement.

Keep the coordinating Agents window open and connected while delegated work runs so messages can flow between sessions. A remote session's final response isn't forwarded automatically. Ask the remote agent to send the result back to the originating chat, as in the example above.

## Delegate tasks to remote machines (Experimental) (cont. 1)

Turning off setting(chat.remoteSessions.tools.enabled) removes the remote delegation tools, but doesn't disconnect remote machines or stop remote sessions that are already running.
