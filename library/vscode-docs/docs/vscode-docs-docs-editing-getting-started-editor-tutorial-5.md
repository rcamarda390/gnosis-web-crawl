---
title: "Tutorial: Get started with Visual Studio Code: Debug the app in the integrated browser"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Get started with Visual Studio Code: Debug the app in the integrated browser."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial-4.md
---

# Tutorial: Get started with Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Get started with Visual Studio Code: Debug the app in the integrated browser.

## Debug the app in the integrated browser

Attach the debugger to the integrated browser tab you used to preview the app. The Run and Debug view doesn't create this configuration automatically, so first add a launch configuration to your workspace.

1. In the Explorer view, create a folder named .vscode. Inside that folder, create a file named launch.json.

1. Add the following configuration to .vscode/launch.json, and then save the file.

    ```json
    {
      "version": "0.2.0",
      "configurations": [
        {
          "type": "editor-browser",
          "request": "attach",
          "name": "Debug recipe app"
        }
      ]
    }
    ```

1. Return to the integrated browser tab that contains your recipe app. If you closed it, right-click index.html in the Explorer view and select Open in Integrated Browser to reopen it.

1. Open app.js. In the addRecipe function, place the cursor on the following line, and then press kbstyle(F9) to set a breakpoint.

    ```javascript
    if (!name || !description) {
    ```

    A red dot appears in the editor margin.

1. Start debugging with kb(workbench.action.debug.start).

    If a picker appears, select Debug recipe app, and then select the integrated browser tab that contains your recipe app.

1. In the integrated browser, enter a recipe name and description, and then select Add recipe.

    Execution pauses at the breakpoint in addRecipe.

Screenshot of the debugger paused at the addRecipe breakpoint

1. Hover over name and description in app.js to inspect their values. You can also inspect them in the Variables section of the Run and Debug view.

1. Press kbstyle(F10) to step over the current line. Use the Debug toolbar to step through more statements, and then select Continue.

1. Confirm in the integrated browser that the new recipe appears. Select Stop on the Debug toolbar to end the debugging session.

Learn more about [debugging in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

## Explore AI-assisted development (optional)

AI isn't required for this tutorial. If you choose to use AI later, both the Chat view and the Agents window can run agents. Use the Chat view to collaborate with an agent in your current workspace, or use the Agents window to orchestrate agent sessions across multiple projects.

* [Follow the agents quickstart for a focused workspace task](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md).
* [Learn agent workflows across both interfaces](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial.md).

## Next steps

You created, edited, previewed, versioned, and debugged a local web app. Continue learning manual editor workflows:

* [Learn editing basics and keyboard shortcuts](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md).
* [Explore source control workflows](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-overview.md).
* [Learn more about running and debugging code](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).
