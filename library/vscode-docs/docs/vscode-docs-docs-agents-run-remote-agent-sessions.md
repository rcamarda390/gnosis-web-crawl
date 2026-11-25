---
title: "Run and manage remote agent sessions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run and manage remote agent sessions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions-2.md
---

# Run and manage remote agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/remote-agent-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run and manage remote agent sessions.

Use remote agent sessions to run tasks on another machine and interact with them from your current device. Connect to a host from the Agents window, then start a new task or continue an existing conversation.

The machines have two roles:

* Host machine: Runs the agent and contains the project, tools, and session.
* Client machine: Runs the application you use to connect and interact with the session.

setting(sessions.keepAwakeWhileWorking) can prevent idle sleep while an Agent Host chat is working. Configure it on the host machine, not the client. See the [AI settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md) for its modes and platform limitations.

Keep the host machine awake, online, and its Agent Host or owning application running. Connecting doesn't transfer the session or copy the project to the client machine.

Make a host available for remote access, then connect to an existing session or start a new remote session. To edit and debug the remote project alongside chat, see Use remote sessions in the Chat view.

## Choose how to connect

Screenshot showing three client groups with directly labeled connections to a host machine. The installed Agents window uses GitHub environments, SSH, or a dev tunnel. The browser-based Agents window uses GitHub environments or a dev tunnel. Other Copilot experiences use GitHub environments. A shared cloud-sessions path connects all three groups to managed cloud.

Choose the workflow that matches what you want to do:

| Your task | Start here | What you need |
|---------------|------------|---------------|
| Continue an existing agent session from another machine. | Use GitHub environments feature(github-environments) from the Agents window on the client machine. | Register the host machine as a GitHub environment and sign in with the same GitHub account on both machines. |
| Run agent tasks on an SSH-accessible development server. | Start a remote session in the Agents window, choosing SSH and a folder on that server. | SSH access to the server. |
| Connect through an existing dev tunnel or use a browser. | Start a remote session with Dev Tunnels in the installed app, or follow the browser workflow. | For a dev tunnel, an authenticated tunnel running on the host. For browser access, either a registered GitHub environment or a dev tunnel. The browser doesn't connect directly over SSH. |
| Edit and debug a remote project while using chat. | Open the project through Remote Development, then use the Chat view. | A remote workspace open in the editor. This is different from opening an existing agent conversation. |
| Run agent tasks without keeping a development machine online. | Start a [cloud session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions). | Managed cloud compute. Starting a cloud session doesn't move an existing session from your own host into the cloud. |

## Choose how to connect (cont. 1)

Opening a remote project in the editor is a separate workflow, described under Use remote sessions in the Chat view.
