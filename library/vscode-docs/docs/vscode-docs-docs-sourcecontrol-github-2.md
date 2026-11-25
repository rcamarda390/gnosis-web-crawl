---
title: "Work with GitHub in VS Code: Setting up a repository"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/github.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Work with GitHub in VS Code: Setting up a repository."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github-3.md
---

# Work with GitHub in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/github.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Work with GitHub in VS Code: Setting up a repository.

## Setting up a repository

### Cloning a repository

You can search for and clone a repository from GitHub using the Git: Clone command in the Command Palette (kb(workbench.action.showCommands)) or by using the Clone Repository button in the Source Control view (available when you have no folder open).

From the GitHub repository dropdown you can filter and pick the repository you want to clone locally.

Screenshot showing the GitHub repository Quick Pick filtered on microsoft/vscode.

Learn more about [cloning repositories and working with remotes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md).

> [!NOTE]
> If you'd like to work on a repository without cloning the contents to your local machine, you can install the [GitHub Repositories](https://marketplace.visualstudio.com/items?itemName=github.remotehub) extension to browse and edit directly on GitHub. Learn more about the [GitHub Repositories extension](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md).

## Pull requests

Use the GitHub Pull Requests and Issues extension's Pull Requests view to create or review a proposed change.

Screenshot showing the Pull Request view.

## Creating pull requests

1. Open your local repository, [create a branch](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md), and [commit your changes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md).

1. Run GitHub Pull Requests: Create Pull Request from the Command Palette (kb(workbench.action.showCommands)), or select Create Pull Request in the Pull Requests view.

1. In the Create view, select the base repository and branch that should receive your changes. Enter a title and description. If the repository has a pull request template, the extension fills in that template.

Screenshot showing the base repository, branch, title, and description in the Create Pull Request view.

1. Select Create. If your branch isn't published, choose a remote you can push to, such as your fork, when prompted.

The extension opens the pull request in Review Mode. Verify the destination branch and changed files before requesting review.

Use the action bar to add Assignees, Reviewers, Labels, or a Milestone. For unfinished work, use Create Draft from the Create button menu. Other options, such as Auto-Merge, depend on repository support and your permissions.

## Reviewing

1. Select a pull request in the Pull Requests view to open its Description.

Screenshot showing a pull request description with review actions.

1. To inspect and test the code locally, first commit or [stash your current changes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md), then select Checkout.

    The extension checks out the pull request branch and enters Review Mode. The Changes in Pull Request view lists the changed files and commits.

Screenshot showing files and commits in the Changes in Pull Request view.

1. Select a file to inspect its diff and add comments. Use Open File to open the working file. Local navigation, IntelliSense, and editing are available in this checked-out workflow.

1. Submit your comments or review from the pull request Description. Approval and merge actions depend on your permissions and the repository's rules.

1. When finished, select Exit Review Mode to return to your previous branch. Preserve any local edits before switching.

## Customize the pull request list

Configure setting(githubPullRequests.queries) to choose which pull requests the view shows. Queries use the [GitHub search syntax](https://docs.github.com/search-github/getting-started-with-searching-on-github/understanding-the-search-syntax).

For example, add this setting to your [settings JSON file](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md):

```json
{
  "githubPullRequests.queries": [
    {
      "label": "Assigned To Me",
      "query": "is:open assignee:${user}"
    }
  ]
}
```
