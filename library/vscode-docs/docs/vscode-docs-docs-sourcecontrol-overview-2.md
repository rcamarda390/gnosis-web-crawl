---
title: "Source control in VS Code: Common workflows"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Source control in VS Code: Common workflows."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-overview.md
---

# Source control in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/overview.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Source control in VS Code: Common workflows.

## Common workflows

### Review changes before committing

Select a file in Changes to review unstaged edits, or in Staged Changes to review what the next commit will contain. Learn how to [review diffs](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md), including partially staged files.

### Stage and commit changes

Staging selects the changes for your next commit. Committing records that snapshot in local Git history, but does not upload it to a server. Learn how to [stage files or individual lines and create a commit](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md).

### Sync with remotes

Push uploads your commits, pull integrates remote commits, and sync pulls before pushing. Learn how to [choose a remote operation](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) and inspect incoming work before integrating it.

### Resolve merge conflicts

When Git cannot combine changes automatically, use inline actions or the 3-way merge editor to resolve them. Follow the [conflict resolution guide](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md) to review the result and complete or cancel the operation.

### Work with branches, worktrees, and stashes

Use a branch to develop a separate line of work, a stash to set aside uncommitted changes, or a worktree to check out another branch in a separate folder. Learn how to [manage branches, stashes, and worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md).

### View commit history

Use the graph for repository history, Timeline for a file's history, and Git blame to identify who last changed a line. Learn how to [inspect commits, compare changes, and find line authorship](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history.md).

## Working with GitHub pull requests and issues

Cloning and pushing to GitHub use built-in Git support. To create or review pull requests and manage issues, install the GitHub Pull Requests and Issues extension. See [which integration to use](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md).

## Other source control providers

While Git support is built-in, you can [install extensions](https://marketplace.visualstudio.com/search?target=VSCode&category=SCM%20Providers&sortBy=Installs) for other version control systems, such as Subversion or Mercurial. Git repositories hosted on Azure DevOps use the built-in Git integration.

Browse available SCM provider extensions in the Extensions view (kb(workbench.view.extensions)) by searching for @category:"scm providers".

<div class="marketplace-extensions-scm-curated"></div>

## Next steps

* [Make your first commit](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md) in a guided practice project.
* [Watch the Git introduction](https://code.visualstudio.com/docs/introvideos/versioncontrol.md) for a visual walkthrough.
* [Check source control compatibility](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-faq.md) for Git clients, authentication, and other providers.
