---
title: "Build with AI in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Build with AI in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview-2.md
---

# Build with AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Build with AI in VS Code.

Use as much or as little AI as your task needs in Visual Studio Code. Get suggestions as you type, collaborate with an agent beside your code, tests, and debugger, or coordinate tasks across projects in the Agents window. Combine these approaches as your work changes.

Choose models from multiple providers and work with the Copilot, Claude, or Codex agent harness, using a supported account or your own API key. A harness provides the tools and workflow around a model. Customizations and plugins help you tailor agents to your work.

Continuity lets you pick up agent work across supported interfaces without starting over. Connect to sessions on your own machine through GitHub environments, or use a cloud session without keeping a local host online.

## Choose where to start

<div class="card-grid">
    <a class="card" href="/docs/agents/quickstart">
        <i class="codicon codicon-hubot" aria-hidden="true"></i>
        <div>
            <p><strong>Complete your first AI task</strong></p>
            <p>New to AI coding? Build and validate a small app with recommended defaults, then review the changes.</p>
        </div>
    </a>
    <a class="card" href="/docs/agents/guides/overview#experienced-agent-fast-track">
        <i class="codicon codicon-tools" aria-hidden="true"></i>
        <div>
            <p><strong>Bring your AI workflow to VS Code</strong></p>
            <p>Already use AI coding tools? Connect your account or model, choose an agent harness, and work in your own repository.</p>
        </div>
    </a>
</div>

* Prefer to start with your own code: [Explore a codebase without changing files](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md), then verify the explanation against your code.
* New to VS Code: First [install the editor and open a workspace](by-subject/vscode-docs/docs/vscode-docs-docs-getstarted-overview.md).

<video src="images/agents-overview/build-with-ai-overview.mp4" title="Video overview of building with AI in VS Code, showing inline suggestions, collaboration alongside code, and task orchestration in the Agents window." autoplay loop controls muted></video>

<a name="what-you-can-do-with-ai"></a>
<a name="ways-to-work-with-agents"></a>

## Choose how you work

Switch between different experiences depending on your task, and continue agent sessions across interfaces to pick up where you left off.

<div class="card-grid">
    <a class="card" href="/docs/editing/ai-powered-suggestions">
        <i class="codicon codicon-edit" aria-hidden="true"></i>
        <div>
            <p><strong>Write code with assistance</strong></p>
            <p>Get inline suggestions as you type, including suggestions for your next edit.</p>
        </div>
    </a>
    <a id="work-alongside-your-code" class="card" href="/docs/agents/run/chat-view">
        <i class="codicon codicon-comment-discussion" aria-hidden="true"></i>
        <div>
            <p><strong>Collaborate alongside your code</strong></p>
            <p>Work with an agent in the Chat view, focused on the current workspace alongside your editor, terminal, tests, and debugger.</p>
        </div>
    </a>
    <a id="delegate-and-manage-tasks" class="card" href="/docs/agents/run/agents-window">
        <i class="codicon codicon-hubot" aria-hidden="true"></i>
        <div>
            <p><strong>Delegate and coordinate work</strong></p>
            <p>Assign tasks and manage agent sessions across projects in the Agents window.</p>
        </div>
    </a>
</div>

An [agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agents.md) uses a model and tools to find relevant code, make changes, and run checks. Both the Chat view and the Agents window run agents. You set the goal, guide the work, and review the results.

For routine work, save a prompt as an [automation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md). Run it locally on a schedule, or use cloud automations feature(cloud-automations) for scheduled or event-triggered repository work that continues while your computer is off. Review a manual run before enabling recurring work.
