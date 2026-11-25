---
title: "Use the Agents window: Open chats in separate windows"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Agents window: Open chats in separate windows."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-6.md
---

# Use the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Agents window: Open chats in separate windows.

## Open chats in separate windows

feature(agents-window-chat-windows)

To keep a conversation and its files on another display, enable setting(sessions.chatWindows.enabled), then right-click a session or chat in the sessions list and select Open in > New Window. The setting is on by default in Insiders.

You can also drag a chat tab or session title out of the window to open it separately, or into another chat window to move it there.

Use Configure Layout in the new window's title bar to show chat and editors side by side or stacked. In the stacked layout, run Agents: Toggle Chat Conversation from the Command Palette to hide the conversation and keep only the input visible.

To rearrange content, hover over the top edge of a chat, editor, or terminal area to reveal its layout handle. Drag the handle to an edge of another area, using the placement preview to choose its new position.

To move the window's chats and editors back to the main window, select More Actions (...) > Move to Main Window in the chat header.

## Review and finish an agent session

When an agent finishes a task, use the Agents window to review its changes, request revisions, and validate the result. Once the work meets your requirements, commit the changes and integrate them into your project, either locally or through a pull request.

Select the session you want to review to make its files, changes, and tools active.

For more in-depth coding or debugging, select Open in Editor to continue a supported project session in the main editor window, with the editor, debugger, and other development tools alongside the conversation.

## Inspect workspace files and changes

In the Secondary Side Bar, use Files to browse the workspace or worktree and Changes to review edits. In Changes, choose Branch for the branch diff, Uncommitted for pending changes, Session for the session's edits, or Last Turn for its latest turn. Review the full relevant change, not only the latest response.

Screenshot showing the Changes panel in the Agents window, with the Files and Changes views visible.

Check that the result meets your requested outcome, preserves required behavior, and contains no unrelated edits.

To provide immediate feedback, open a file's diff, select a range, and use the feedback controls to leave range-based feedback for the agent. For detailed review and recovery controls, see [Review AI-generated code edits](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).

## Validate changes

Run the project's tests, build, and any manual checks needed to verify the requested behavior. Check the output for failures or skipped checks rather than relying only on the agent's summary.

* Select Terminal in the session activity bar to run commands in that session's folder or worktree.

* Use the tasks control in the application title bar to run a configured task, or define a new one.

* For a web app, select a localhost link or open an HTML file in the [integrated browser](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md). You can also ask the agent to [use browser tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md), then verify the result yourself.

If a check fails, send the evidence to the same session, request a correction, and repeat the affected checks.

## Commit changes

For uncommitted changes, open Changes, select Uncommitted from the changeset dropdown, and then select Commit. VS Code generates a commit message and commits all current changes in the session's Git repository, so review them first. The available Git actions depend on the session type.

Generating the commit message requires [signing in to GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md), even when the session uses another provider's credentials.

> [!IMPORTANT]
> The Commit action uses git commit --no-verify, which skips pre-commit and commit-msg hooks. Commits made by Create PR also skip these hooks. Run your project's required checks before using either action.
