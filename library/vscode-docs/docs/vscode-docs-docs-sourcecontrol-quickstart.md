---
title: "Quickstart: use source control in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/quickstart.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Quickstart: use source control in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart-2.md
---

# Quickstart: use source control in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/quickstart.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Quickstart: use source control in VS Code.

Create a small practice repository, save a file in Git history, and verify your first commit in Visual Studio Code. You don't need a hosting account or an existing project. Publishing your work online is an optional final step.

<a name="option-a-clone-a-repository-locally"></a>

If you want to work on an existing project instead, [clone a repository](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md), then follow [staging and committing changes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md). Choose a repository you can push to, or [fork it first](https://docs.github.com/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo) if you plan to contribute changes.

## Prerequisites

1. Install [Visual Studio Code](https://code.visualstudio.com/download) and [Git](https://git-scm.com/downloads).

1. In VS Code, select Terminal > New Terminal, then check that Git is available:

    ```bash
    git --version
    ```

    You should see a Git version number. If the command isn't found, restart VS Code after installing Git. If it still fails, see [source control troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md).

1. Configure the author name and email for your commits. Replace the placeholders with your details:

    ```bash
    git config --global user.name "<your-name>"
    git config --global user.email "<your-email>"
    ```

    Skip this step if your identity is already configured. These values identify the author in Git history, not your sign-in credentials. The --global option sets the default for your repositories. If you publish commits, their author information is also shared.

<a name="option-b-initialize-a-repository-in-a-local-folder"></a>

## Step 1: Open a project

1. Create an empty folder named git-practice outside any existing Git repository.

1. Open the folder in VS Code with File > Open Folder....

    If prompted, confirm that you trust this folder you created. Only trust other projects when you know their source. Learn about [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md).

1. Open the Source Control view (kb(workbench.view.scm)) and select Initialize Repository.

Screenshot showing the Initialize Repository button in the Source Control view.

    If the button isn't visible, open the Command Palette (kb(workbench.action.showCommands)) and run Git: Initialize Repository.

Your folder is now a local Git repository. It has no commits yet, and nothing has been uploaded.

## Step 2: Make changes and review

1. In the Explorer view (kb(workbench.view.explorer)), create a file named README.md.

1. Add the following content and save the file (kb(workbench.action.files.save)):

    ```markdown
    # Git practice

    My first Git repository.
    ```

1. Open the Source Control view. README.md appears under Changes, marked U for untracked. Git can see the new file, but it isn't part of a commit.

1. Select README.md under Changes to review its contents.

    For a new file, all its contents are new. For files already tracked by Git, this view shows the edits that aren't staged yet.

Saving writes the file to disk. It does not create a Git commit.
