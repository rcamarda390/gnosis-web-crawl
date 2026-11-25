---
title: "Core editor features: Get oriented"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Core editor features: Get oriented."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-overview-3.md
---

# Core editor features

> Source: https://code.visualstudio.com/docs/editing/getting-started/overview.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Core editor features: Get oriented.

## Get oriented

The VS Code window is called the workbench. The [user interface](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) centers on the editor and provides dedicated views for files, search, source control, running and debugging, and extensions. The Activity Bar switches between these views, while the Panel hosts supporting tools such as the terminal, Problems view, and debug console.

A [workspace](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspaces.md) represents the project you have open. A workspace can contain one or more folders and gives VS Code the context to restore your open files and layout, apply project-specific settings, and store task and debug configurations. You can also open an individual file when you do not need project context.

## Edit code

The editor combines general text-editing features with language-aware assistance. Use [basic editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) features such as multiple cursors, search and replace, and automatic save in any text file. For supported programming languages, [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) uses information about your code to provide completions, parameter information, and inline documentation.

[Code navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) helps you move between definitions, references, and symbols across a project. You can transform code with language-aware [refactoring tools](by-subject/vscode-docs/docs/vscode-docs-docs-editing-refactoring.md) and reuse common code with [snippets](by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md). These capabilities come from built-in language support and extensions, so the exact features vary by language. Visit the [language documentation](https://code.visualstudio.com/docs/languages/overview.md) to set up support for your technology stack.

## Run, debug, and test

Running, debugging, and testing form a continuous loop as you make changes. VS Code brings each activity into the workbench while continuing to use the tools and runtimes from your project.

Automate builds, scripts, and other recurring commands with [tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md). Use the [debugger](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) to control program execution with breakpoints, step through code, and inspect application state. The [Testing view](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-testing.md) uses testing extensions to discover tests and lets you run, debug, and review results alongside your code.

## Manage source control

Integrated [source control](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-overview.md) keeps the history and state of your project close to the code. See which files changed, review inline differences, and move between edits and source control operations without losing context.

VS Code includes Git support for [reviewing, staging, and committing changes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md), [managing branches and worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md), and [resolving merge conflicts](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md). You can also [collaborate on GitHub](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md), and extensions can add support for other source control systems.

## Use the integrated terminal

The [integrated terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) runs a full shell inside the workbench, so you can use the same command-line tools and workflows you use in an external terminal. New terminals start in the context of your workspace, and you can keep multiple terminals open, split them, or move them into the editor area.

Choose and configure your preferred shell with [terminal profiles](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-profiles.md). [Shell integration](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-shell-integration.md) adds awareness of commands and their output for navigation, command status, and other editor features. You can also personalize the [terminal appearance](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-appearance.md).
