---
title: "Agent Host architecture: Session lifetime and client dependencies"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/agent-host.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent Host architecture: Session lifetime and client dependencies."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-host-4.md
---

# Agent Host architecture

> Source: https://code.visualstudio.com/docs/agents/concepts/agent-host.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent Host architecture: Session lifetime and client dependencies.

## Session lifetime and client dependencies

The Agent Host includes the baseline capabilities needed to manage sessions and work with the workspace without a connected client. A client can disconnect and reconnect to the same session.

An active turn can continue after its project window closes while the Agent Host remains running. For sessions managed by desktop VS Code on your machine, keep the application running. Closing a project folder is different from quitting the application.

For sessions on your own remote machines, keep the machine and the process serving the session running. Reconnecting to a session does not mean that active work continued while its host process was stopped or its machine was shut down.

Cloud session execution doesn't depend on keeping your local application open. The service manages the environment's availability and lifetime. A stored conversation doesn't guarantee that its cloud environment is still available. See [continue an existing cloud session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md).

Connected clients can contribute tools, such as browser tools or tools from installed extensions. The Agent Host adds those definitions to the session and routes each tool call back to the contributing client. These tools require that client to remain connected. Learn how to [manage tool availability](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md).

## Agent Host Protocol

[Agent Host Protocol](https://microsoft.github.io/agent-host-protocol/) is an open, agent-agnostic protocol between a host and its clients. It uses JSON-RPC for communication and immutable state with pure reducers for synchronized session data.

The host is the source of truth. Each client subscribes to URI-addressed channels for resources such as sessions, chats, terminals, and changesets. The client receives an initial state snapshot followed by ordered actions. If the connection drops, the client reconnects and receives missed actions or a fresh snapshot.

For protocol definitions and implementation details, see the [Agent Host Protocol source repository](https://github.com/microsoft/agent-host-protocol).

## Run a standalone host

To run your own standalone Agent Host, use code agent host. By default, the command starts a server on localhost and protects it with a connection token. Use the --tunnel option to expose it through a dev tunnel.

<a name="behavior-on-the-extension-host"></a>

## Local and existing extension-host sessions

Not every agent session uses the Agent Host. Sessions use the extension host in these cases:

* You select the Local harness feature(local-harness) when you create a session.
* You continue a session that was created with the earlier extension-host architecture, before Agent Host-backed sessions were available.

Extension-host sessions are closely integrated with the current editor window and its extensions. This integration comes with a tradeoff: the window owns the session, so closing the window stops ongoing work, and you can't continue the session from another interface.

Agent Host sessions are owned by a dedicated process instead of an individual editor window. They can continue after you close the window and can be reopened from supported interfaces while the host remains running. Running agents in a separate process also prevents a busy extension host from blocking them. However, tools contributed by an editor window, such as tools from installed extensions, remain available only while that window is connected.

The process boundary also affects how you review edits, configure the agent, and continue sessions. For task-specific differences, see the following guides:
