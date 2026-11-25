---
title: "Troubleshoot source control: Git authentication prompts appear repeatedly"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Troubleshoot source control: Git authentication prompts appear repeatedly."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting-4.md
---

# Troubleshoot source control

> Source: https://code.visualstudio.com/docs/sourcecontrol/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot source control: Git authentication prompts appear repeatedly.

## Git authentication prompts appear repeatedly

If setting(git.autofetch) is on, background fetches can trigger repeated authentication prompts even when you haven't selected a Git action. Automatic fetching is off by default in the editor window and on by default in the Agents window.

Check the Git Output window to see which command triggered the prompt. Configure a [Git credential helper](https://docs.github.com/get-started/getting-started-with-git/caching-your-github-credentials-in-git) to store valid credentials for the remote. If you don't want background fetches, turn off setting(git.autofetch). This stops those fetches but doesn't fix credentials needed for manual fetch, pull, or push operations.

## Git actions are unavailable after initializing a repository

Push, pull, and sync require a remote repository. Initializing a local repository doesn't create a remote. To connect to an existing hosted repository, [add a remote](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md). To create a new GitHub repository, use [Publish to GitHub](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md).

After adding a remote, [push your committed branch](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) and accept the prompt to publish it if it has no upstream. The branch then has an upstream for synchronization. Local actions, such as staging and committing, don't require a remote.

## VS Code reports that a repository is potentially unsafe

Git blocks operations in a repository owned by a different operating-system user. This protects you from running Git configuration or hooks from an untrusted repository.

Select Manage Unsafe Repositories in the Source Control view or notification. Review the repository location before you mark it as safe. Marking a repository as safe adds its location to Git's [safe.directory configuration](by-subject/git/general/git-git-config.md).

On Windows, this can happen when you clone a repository from an application running as administrator and later open it from an application that isn't running as administrator.

## VS Code doesn't detect a repository in a parent folder

VS Code doesn't automatically open Git repositories in parent folders because doing so can expose changes outside the folder you intended to work with.

When VS Code detects a repository in a parent folder, use the notification or Source Control welcome view to open it. To always open repositories in parent folders, set the setting(git.openRepositoryInParentFolders) setting to always.

## Open the Git Output window

VS Code uses your machine's Git installation for source control operations. The Git Output window records the Git executable, commands, errors, timestamps, and command duration.

Open the Git Output window in one of these ways:

* In the Source Control view, select More Actions (...) > Show Git Output.
* Run Git: Show Git Output from the Command Palette (kb(workbench.action.showCommands)).
* Open the Output panel (kb(workbench.action.output.toggleOutput)) and select Git from the channel list.

Screenshot showing the Git output channel in the Output panel.

Review the most recent command and error message. The first error after the command is usually more useful than later errors that result from it.

> [!TIP]
> By default, the Git Output window shows standard output only when a command fails. Use the setting(git.commandsToLog) setting to choose commands that should always log their standard output.

## Filter and search Git logs

Use the Output panel filters to reduce the amount of log information:

* Select a log level such as trace, debug, info, warning, or error. The default level is info.
* Select a category such as git or repository. Select git to focus on commands executed by Git.

Screenshot showing log level and category filters in the Git Output window.

Use the search box (kb(actions.find)) to find a command, repository path, or error. The search box supports regular expressions.

Screenshot showing search results in the Git Output window.
