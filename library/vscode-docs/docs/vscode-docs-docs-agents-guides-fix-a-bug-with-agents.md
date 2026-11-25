---
title: "Tutorial: Fix an API bug with an agent"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/fix-a-bug-with-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Fix an API bug with an agent."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents-2.md
---

# Tutorial: Fix an API bug with an agent

> Source: https://code.visualstudio.com/docs/agents/guides/fix-a-bug-with-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Fix an API bug with an agent.

Most software work starts with existing code and a bug report, not an empty project. In this tutorial, you use an AI agent in Visual Studio Code to investigate why a paginated API skips records, add a regression test that proves the bug, implement a focused fix, and verify the result.

You work through five checkpoints: reproduce the symptom, review the diagnosis, observe a failing test, verify the fix, and review the diff. The walkthrough uses the Copilot harness in the Chat view.

If you already have a bug to investigate, apply the workflow to your own project instead of setting up the sample.

> [!NOTE]
> The sample API fits in one file and uses only built-in Node.js modules, so you can focus on the debugging workflow. The same process applies when request handling, application logic, and tests are spread across a larger project.

## Prerequisites

To complete this tutorial, you need:

* [Download and install Visual Studio Code](https://code.visualstudio.com/download).
* [Enable AI features in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-getstarted-overview.md).
* Install [Node.js 22 or later](https://nodejs.org/en/download).
* Install [Git](https://git-scm.com/downloads) and configure it for commits.

## Set up the sample API

Start with an API that has working tests but contains a pagination bug.

1. Create a folder named pagination-bug and initialize a Git repository in it:

    ```bash
    mkdir pagination-bug
    cd pagination-bug
    git init
    ```

1. In VS Code, select File > Open Folder, and then open the pagination-bug folder.

1. Create a file named issues-api.js and paste in the following code:

    <details>
    <summary>Expand and copy the sample API code</summary>
