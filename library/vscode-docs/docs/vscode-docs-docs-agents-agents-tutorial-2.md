---
title: "Tutorial: Agentic coding in VS Code: Start an agent session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agents-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Agentic coding in VS Code: Start an agent session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial-3.md
---

# Tutorial: Agentic coding in VS Code

> Source: https://code.visualstudio.com/docs/agents/agents-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Agentic coding in VS Code: Start an agent session.

## Start an agent session

1. Select New at the top of the left sidebar to start a new agent session.

Screenshot of starting a new agent session in the redesigned new-session input.

    The sidebar shows your list of active agent sessions, grouped by workspace. You can use the sessions list to switch between sessions and their workspace context.

    > [!TIP]
    > If you want to ask a general question, you can also start a chat session that is not tied to a specific workspace.

1. Because the Agents window can operate across different projects, select the myportfolio folder you created earlier from the dropdown. This folder becomes the primary execution workspace for the session.

    If VS Code asks whether you trust the folder, select Trust.

    > [!IMPORTANT]
    > When you download code from the internet, review the code before trusting it to make sure it's safe to run. Get more info about [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md).

1. Configure the following settings for the session. Keep the default values for any other options.

    | Control | Value | Short description |
    |---------|-------|-------------------|
    | Session Target | Copilot | Uses the Copilot agent harness to run the session on your machine. |
    | Agent | Agent | Uses tools to plan, edit files, run commands, and validate the result. |
    | Language model | Auto | Automatically selects a model based on task complexity and availability. |
    | Permissions | Manual permissions | Requests your approval for running tools or accessing resources. The agent can make file edits in your project folder. |

Screenshot showing the Copilot Session Target, Agent, and Manual permissions in the redesigned new-session input.

1. Enter the following prompt in the chat input and press kbstyle(Enter):

## Start an agent session (cont. 1)

    ```prompt
    Create a personal portfolio page with HTML, CSS, and JavaScript in separate files. Include a header with my name and a short bio, a section for projects with cards, and a contact section. Use modern styling and add some sample content.
    ```

1. The agent analyzes your request, plans the work, and then starts creating and editing files. If it encounters errors, it self-corrects or asks for clarification and approval.

Screenshot of the agent generating the portfolio page files in the Agents window.

    The Copilot agent harness applies and saves edits directly to your project folder. Review the resulting diffs before you commit the changes.

    > [!TIP]
    > If the agent heads in the wrong direction, [steer or stop the request](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md). Stopping doesn't undo completed actions. To undo workspace file changes from a request, [restore a checkpoint](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).
