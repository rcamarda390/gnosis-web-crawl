---
title: "Troubleshoot source control"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Troubleshoot source control."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting-2.md
---

# Troubleshoot source control

> Source: https://code.visualstudio.com/docs/sourcecontrol/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot source control.

Use this article to resolve common Git problems in Visual Studio Code. Start with the symptom that matches your problem, then use the Git Output window to collect more information if the suggested fix doesn't resolve it.

## Git not found

If VS Code reports 'Git not found', it can't locate a Git executable in the environment where your repository is open.

1. Run git --version in a terminal in that environment. For a remote workspace, check the remote environment, not only your local machine.

1. If the command isn't found, follow the [Git installation prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md), then restart VS Code.

1. If Git works in the terminal but not in VS Code, check the Git Output window for the executable paths it tried. If needed, set setting(git.path) to the full path of the Git executable, then restart VS Code.

When detection succeeds, the Git Output window shows the Git executable and version, and the Source Control view can open your repository.

## A commit fails because user.name or user.email is missing

The error 'Make sure you configure your "user.name" and "user.email" in git' means Git doesn't have the author identity needed to create a commit. Signing in to your Git hosting service doesn't configure this identity.

1. In a terminal opened in the repository folder, check the effective values:

    ```bash
    git config --get user.name
    git config --get user.email
    ```

1. Set any missing or incorrect values for this repository:

    ```bash
    git config user.name "<your-name>"
    git config user.email "<your-email>"
    ```

    These commands affect only the current repository. To use the same identity across repositories, follow the [global configuration steps](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md).

1. Retry the commit. The new commit uses the configured name and email. This doesn't change existing commits.

## Ignored files still appear in Source Control

Git ignore rules apply to untracked files. Adding a file to .gitignore doesn't stop Git from tracking a file that is already committed or staged.

1. In a terminal opened in the repository folder, check whether the file is in Git's index:

    ```bash
    git ls-files -- "<file>"
    ```

1. If the command lists the file, Git is tracking it. If you only staged a new file, [unstage it](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) and add an ignore rule. If the file is already committed, keep it tracked or use the procedure below to stop tracking it.

1. If the command doesn't list the file, inspect the ignore rule that applies:

    ```bash
    git check-ignore -v -- "<file>"
    ```

    Correct missing or negated patterns in .gitignore. A pattern beginning with ! makes a matching file eligible for inclusion again. See the [Git ignore pattern reference](by-subject/git/general/git-gitignore.md) for pattern syntax. After a matching ignore rule applies, the untracked file no longer appears as a change.

The setting(files.exclude) setting hides files in the Explorer. It doesn't change Git tracking or ignore rules.

## Stop tracking a file without deleting the local copy

Use this procedure only when an already committed file should no longer be part of the repository:

> [!CAUTION]
> Removing a tracked file from Git's index stages a deletion from the repository, not from your working folder. Committing and pushing it changes tracking for everyone. When collaborators pull the commit, Git can remove their tracked copies. Coordinate this change before sharing it. The file remains in earlier commits.

1. Add an ignore rule for the file to .gitignore.

1. Remove the file from Git's index while keeping your working copy:

    ```bash
    git rm --cached -- "<file>"
    ```

1. Review and commit .gitignore and the staged deletion when you're ready to share the tracking change.

After the commit, your local file remains on disk and is ignored. To hide a file from the Explorer without changing repository tracking, use setting(files.exclude) instead.
