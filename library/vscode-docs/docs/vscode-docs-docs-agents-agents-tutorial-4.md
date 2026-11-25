---
title: "Tutorial: Agentic coding in VS Code: 3. Continue working with agents in the editor"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agents-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Agentic coding in VS Code: 3. Continue working with agents in the editor."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial-3.md
---

# Tutorial: Agentic coding in VS Code

> Source: https://code.visualstudio.com/docs/agents/agents-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Agentic coding in VS Code: 3. Continue working with agents in the editor.

## 3. Continue working with agents in the editor

{% action-card title="Explore the Chat view" display="sidebar" %}
You can use the Chat view alongside your editor to let agents assist you with coding tasks in your active workspace.

* [Learn about the Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md)

{% /action-card %}

For some changes, you might prefer a code-first approach, where your focus is on writing code and Copilot assists you in the process. For example, you might want to add a theme switcher and fine-tune the styles as you go. For this approach, continue the same Copilot harness session in the Chat view.

## Open the editor for your workspace

1. In the Agents window, select the Open in Editor button in the title bar to open the active workspace in the editor.

Screenshot of the Open in Editor button in the Agents window title bar.

    This opens a new VS Code window with your workspace. The Chat view is still open in the right sidebar, so you can interact with agents while you work in the editor.

1. Notice that the left sidebar shows the Explorer view, which displays the files in your workspace. Select a file to open it in an editor tab in the main area.

Screenshot of the editor showing the Explorer view with the portfolio files and the Chat view with the active agent session.

    The Chat view in the right sidebar shows the ongoing agent session you created previously in the Agents window.

## Continue the session from the Chat view

The Chat view is located in the Secondary Side Bar, alongside your editor tabs. The same Copilot harness session remains active when you move between the Agents window and the editor.

1. Enter the following prompt in the chat input and press kbstyle(Enter):

    ```prompt
    Add an accessible theme switcher button that toggles between light and dark color themes. Persist the selected theme across page reloads, update the button label to describe the theme it applies, and keep the layout responsive on narrow screens.
    ```

    Copilot applies and saves the changes directly to your project files.

1. Open the Source Control view to review the files that Copilot changed. Select a file to inspect its diff.

    You can also select a changed file in the Chat view to open its diff.

1. Select the index.html file and select the Open in Integrated Browser (globe) button in the title bar.

1. In the integrated browser, validate the changes:

    * Select the theme switcher and verify that the page colors and button label change.
    * Resize the browser to a narrow width and verify that the content remains readable and the project cards adapt to the available space.
    * Use kbstyle(Tab) to focus the theme switcher, and then use kbstyle(Enter) or kbstyle(Space) to toggle the theme.

1. If a check fails, describe what you observed to Copilot in the Chat view. For example:

    ```prompt
    The selected theme resets after I refresh the page. Persist the theme selection and verify that it is restored when the page loads.
    ```

1. Review the final changes in the Source Control view and commit them to your Git repository.

Congratulations! You built a portfolio page with Copilot by using both an agent-first and code-first approach. You continued the same session across the Agents window and the Chat view, and used the integrated browser to preview and validate the result.

## Next steps

{% action-card title="Use agents in your own project" display="sidebar" %}
Apply the same prompt, review, and validation workflow to a bounded task in an existing project.

* [Apply the workflow to your project](by-subject/vscode-docs/docs/vscode-docs-docs-agents-best-practices.md)

{% /action-card %}

To go deeper with agentic coding in Visual Studio Code, get more info about how to:

* [Explore an unfamiliar codebase without changing files](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-explore-a-codebase.md)

* [Review the recommended security baseline](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)

* [Continue a cloud agent session from your terminal](by-subject/vscode-docs/docs/vscode-docs-docs-agents-cloud-continuity-tutorial.md) (Experimental)

* [Find a guide for your next task](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-overview.md)
