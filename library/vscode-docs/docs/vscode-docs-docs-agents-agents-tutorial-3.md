---
title: "Tutorial: Agentic coding in VS Code: Preview and iterate on the design"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agents-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Agentic coding in VS Code: Preview and iterate on the design."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial-4.md
---

# Tutorial: Agentic coding in VS Code

> Source: https://code.visualstudio.com/docs/agents/agents-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Agentic coding in VS Code: Preview and iterate on the design.

## Preview and iterate on the design

The Agents window is great for workflows where you hand off tasks to the agent and then validate the outcome, rather than the specific code changes. With the integrated browser, you can preview the agent's work without having to leave VS Code.

To preview the generated portfolio in the integrated browser:

1. Select the Files tab in the left sidebar, right-click the index.html file and select Open in Integrated Browser.

    The Files tab shows all files in the workspace, similar to the Explorer view in the editor.

Screenshot of the Files tab in the Agents window, showing the portfolio files and the Open in Integrated Browser option.

1. The integrated browser opens in a new tab in the Agents window, and you can interact with the page as you would in a normal browser.

Screenshot of the portfolio page open in the integrated browser in the Agents window.

1. Let's make a design change to the page. In the integrated browser, select the Add Element to Chat button to enter selection mode.

Screenshot of the integrated browser toolbar, highlighting the Add Element to Chat button.

1. Hover over the page and select an element you want to change, for example select the main title.

    The agent adds the selected element to your prompt as context, including its HTML, CSS, and a screenshot.

1. In the chat input, enter a prompt that describes the change you want, and press kbstyle(Enter). For example:

    ```prompt
    Use a gradient color for the text and use cursive.
    ```

1. The agent applies the change to the element you selected. Refresh the page in the integrated browser to see the updates.

## Review and commit the changes

Before you commit the agent's work, review the code changes that the agent applied. The Changes panel shows diffs for every file the agent created or modified during its session. To review and commit the file changes:

1. Select the Changes panel to see the diffs of the files the agent added or modified. Each item also shows change stats and an add/delete/update indicator.

Screenshot of the Changes panel in the Agents window, showing the list of files changed by the agent.

    For keyboard and screen reader access to the diffs, use the [Accessible Diff Viewer](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md).

1. Open the diff from the index.html file and select a block of text to open the inline feedback flow. Enter your feedback and then select Submit.

Screenshot of the inline feedback flow in the diff view, showing a block of text selected for feedback.

    Notice that your feedback is added to the chat conversation, and the agent processes it and applies the change to the file. You can continue to provide feedback on other changes in the diff view.

1. From the changes dropdown, select Uncommitted Changes to see the changes that have not yet been committed to your Git repository.

    Use the changes dropdown to switch between branch changes, uncommitted changes, all changes from the session, and changes made during the last agent turn.

Screenshot of the Uncommitted Changes view in the Changes panel, showing the list of files with uncommitted changes.

1. Now select Commit Changes in the Changes panel to save the agent's changes to your Git repository.

    VS Code automatically creates a commit message based on the agent's prompt and the changes it made.

    After committing the changes, the branch changes and uncommitted changes are now empty because there are no pending changes. The change stats are also cleared from the session entry in the session list.
