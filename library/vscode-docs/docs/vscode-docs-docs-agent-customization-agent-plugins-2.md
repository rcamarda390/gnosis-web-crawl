---
title: "Agent plugins in VS Code: Install a plugin from a marketplace"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugins in VS Code: Install a plugin from a marketplace."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins-3.md
---

# Agent plugins in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugins in VS Code: Install a plugin from a marketplace.

## Install a plugin from a marketplace

1. Open the Agent Customizations editor by running Chat: Open Customizations from the Command Palette, selecting Open Customizations in the Chat view title bar, or selecting Customizations in the Agents window sidebar.

1. Browse available plugins from your configured marketplaces.  Available sources depend on the selected harness and organization policy.

    * In the unified Customization Marketplace (Preview), select Browse and use the source menu to choose a plugin marketplace, or search across available sources.
    * If the unified Browse page isn't available, select Plugins and then Browse Marketplace to find available plugins.

1. Select a plugin to review its publisher, included customizations, and Plugin README, when provided.

1. Select Install to install a plugin.

    The first time you install a plugin from a new marketplace, VS Code shows a trust prompt. Review the marketplace source before confirming. Trusting a marketplace doesn't replace reviewing each plugin's contents, setup requirements, or future updates.

## Install a plugin from source

You can install a plugin directly from a Git repository or local folder without adding a full marketplace first. For a repository URL, VS Code clones and installs the plugin.

1. In the Agent Customizations editor, select Plugins, then select the add (+) button next to User or Workspace, depending on where you want to install the plugin.

1. Enter a Git repository URL (for example, https://github.com/rwoll/markdown-review) or a local folder path.

Alternatively, run Chat: Install Plugin from Source from the Command Palette.

## Try a document-review workflow

The community [Markdown Review plugin](https://github.com/rwoll/markdown-review) provides a skill that opens a Markdown file in a browser for comments and returns the feedback to the agent. Use it to check the full workflow, not just whether a plugin appears in the editor.

For this example, open a local project with the Copilot harness. Install Node.js with npx available and use a machine where you can open a local browser. Review the plugin's README and bundled markdown-plan-review-feedback skill before installing.

1. Install the plugin from source using https://github.com/rwoll/markdown-review. Choose User for a personal trial.

1. Start a fresh Copilot session in your project and enter:

    ```prompt
    Create plugin-review.md with a short documentation plan for this repository.
    Use the Markdown Review plugin to open it for my review, then summarize
    the feedback I submit. Do not change application code.
    ```

1. Inspect the skill and tool activity. Review any approval request before the publisher's CLI runs. The workflow launches a temporary local web server and opens the review UI in your browser.

1. Add a comment to the document in the browser, then submit your feedback.

1. Check that the agent receives your comment and accurately summarizes it. Confirm that the Markdown file exists and no application code changed.

The workflow succeeds when you can trace your browser comment back to the agent's response. If the browser doesn't open or feedback doesn't return, check the plugin's runtime requirements and command output before repeating the request.

After the trial, close the review tab and remove plugin-review.md if you don't need it. You can uninstall the plugin if you don't want to keep the workflow.
