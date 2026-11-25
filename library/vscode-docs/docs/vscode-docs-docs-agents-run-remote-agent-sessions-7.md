---
title: "Run and manage remote agent sessions: Manage remote environments (Experimental) (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run and manage remote agent sessions: Manage remote environments (Experimental) (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-8.md
---

# Run and manage remote agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run and manage remote agent sessions: Manage remote environments (Experimental) (cont. 2).

## Manage remote environments (Experimental) (cont. 2)

#### Share a remote as a GitHub environment

feature(github-environments)

Share an SSH host, WSL distribution, or dev tunnel to continue its agent sessions through GitHub environments, including from another machine. Sharing requires GitHub environments to be enabled and available for your account, and a remote Agent Host that supports sharing.

1. In Manage Remote Environments, connect to the remote.
1. On its row, select More Actions (...) > Share as GitHub Environment. Complete any sign-in prompts.
1. When you disconnect from the shared remote, choose what should happen:

    | Choice | Effect |
    |---|---|
    | Keep Sharing | End the direct connection but keep the remote Agent Host running and available as a GitHub environment. |
    | Stop Sharing | Stop sharing the remote as a GitHub environment, then disconnect. |
    | Cancel | Keep the direct connection. |

With Keep Sharing, the remote appears as a GitHub environment in remote environment management and the environment picker. Continue its existing sessions without starting new conversations. Their pins and groups are preserved. On another machine, sign in with the same GitHub account.

When you reconnect directly, the same sessions return to that connection and the separate GitHub environment entry is hidden. Sessions aren't duplicated.

To stop sharing while directly connected, select More Actions (...) > Stop Sharing as GitHub Environment on the remote's row.

Keep the remote machine running and reachable. Keep Sharing doesn't move execution to managed cloud compute. Sharing grants access to the host's supported sessions, tools, and workspace resources. Review [remote connection security](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md) before enabling it.

#### Find and organize remote machines

## Manage remote environments (Experimental) (cont. 3)

Use the search field to find a remote machine. Select Filter in that field to choose Sort By or Group By. Sorting and grouping are remembered for your profile. Use Reset Filter to restore the defaults.

Connected means this window has an active connection. Available means you can try connecting, not that the host is confirmed reachable. SSH hosts aren't checked for reachability before you connect. Last Activity and System can show previously observed information rather than live measurements.

Select Connect on a row to use that environment. When New Session is available on a connected row, it opens a new session with that environment selected. To continue an existing task, select its session from the sessions list instead.

Keep these behaviors in mind:

* Disconnecting doesn't stop running tasks. Refreshing discovers machines without connecting.

* Use More Actions (...) > Rename or Hide from Environment Picker to change how a machine appears on this client. Hiding doesn't disconnect it or remove sessions. Leave a name empty to restore the default.

* Removal actions in More Actions have different effects depending on the connection:
  * Remove Environment removes a GitHub environment registration and disconnects this client. The environment can reappear if its owning application registers it again.
  * Forget SSH Connection forgets an eligible saved SSH connection and disconnects this client. It doesn't change your SSH configuration.
  * Delete Dev Tunnel deletes the tunnel registration and disconnects its clients. Stop hosting a tunnel from this application before deleting it. A machine that starts hosting the tunnel again can recreate it.

  These connection-removal actions don't delete files on the remote machine. Delete Dev Container for a standalone container is different: it removes the container and its Docker volumes, including workspace files, and its sessions can no longer continue. Save any work you need elsewhere first.
