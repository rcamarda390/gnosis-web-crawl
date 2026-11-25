---
title: "Working with repositories and remotes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/repos-remotes.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Working with repositories and remotes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes-2.md
---

# Working with repositories and remotes

> Source: https://code.visualstudio.com/docs/sourcecontrol/repos-remotes.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Working with repositories and remotes.

Use VS Code to connect a local Git repository to a remote, review incoming commits, and share your work. Choose the task that matches your repository:

| Task | Start here |
|------|------------|
| Get a local copy of an existing remote repository | Clone repositories |
| Create a GitHub repository for a local project | Publish to GitHub |
| Connect a local repository to an existing remote | Add a remote |
| Download or upload commits | Choose between fetch, pull, push, and sync |
| Choose which repository an action applies to | Working with repositories |

If you haven't set up Git yet, start with the [source control quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md). If an operation fails, see [source control troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md).

## Understanding remotes

A remote is a named connection to another Git repository, often hosted on a service such as GitHub, Azure DevOps, or GitLab. It identifies where to retrieve or share commits.

When you clone a repository, Git automatically creates a remote named origin that points to the original repository. You can work with multiple remotes if you need to interact with different servers or repositories.

Working with remotes involves three main operations:

* Fetch: downloads commits from the remote without changing your working files. This lets you see what others have done without merging their changes into your work.

* Pull: fetches remote commits and integrates them into your current branch. Git can fast-forward, merge, or rebase, depending on your history and Git configuration. Pull can change your working files and require conflict resolution.

* Push: uploads your local commits to the remote so others can access your changes. It doesn't upload uncommitted changes or pull remote commits.

Diagram of Git fetch, pull, and push operations between local and remote repositories.

The diagram illustrates a pull that merges. A pull configured to rebase integrates the fetched commits by replaying local commits instead.

An upstream branch associates your local branch with a branch on a remote. VS Code uses this association for pull, push, and sync, and to show incoming and outgoing commit counts. If your branch has no upstream, pushing prompts you to publish the branch. Publishing a branch pushes its commits and sets its upstream.

## Add a remote

To add a new remote to your repository:

1. In the Source Control view (kb(workbench.view.scm)), select More Actions (...) > Remotes > Add Remote.

    Alternatively, run the Git: Add Remote command from the Command Palette (kb(workbench.action.showCommands)).

1. Enter the remote URL.

1. Enter a name for the remote (for example, origin for your first remote or upstream for the original repository of a fork).

Your repository now has a remote that you can fetch from or push to. Adding a remote doesn't upload commits or set an upstream branch. Use Push to publish a local branch when you're ready to share it.

Use Git: Remove Remote to remove the connection from your local repository. Removing a remote doesn't delete the hosted repository or your local commits.
