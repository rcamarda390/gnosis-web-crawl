---
title: "Work with GitHub in VS Code: Use AI assistance for pull requests"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/github.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Work with GitHub in VS Code: Use AI assistance for pull requests."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github-4.md
---

# Work with GitHub in VS Code

> Source: https://code.visualstudio.com/docs/sourcecontrol/github.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Work with GitHub in VS Code: Use AI assistance for pull requests.

## Use AI assistance for pull requests

AI assistance is optional. To generate a pull request title and description, select the sparkle icon <i class="codicon codicon-sparkle"></i> next to the title field, then review the generated text.

This action uses the utility model configured by setting(chat.utilitySmallModel), not the model selected for a chat or agent session. See [utility model setup and requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md).

You can also [review proposed changes with AI](https://docs.github.com/en/copilot/using-github-copilot/code-review/using-copilot-code-review?tool=vscode) before creating the pull request. Review the feature requirements in that guide and select Code Review in the GitHub Pull Request view.

## Creating issues

Issues can be created from the + button in the Issues view and by using the GitHub Issues: Create Issue from Selection and GitHub Issues: Create Issue from Clipboard commands. They can also be created using a Code Action for "TODO" comments. When creating issues, you can take the default description or select the Edit Description pencil icon in the upper right to bring up an editor for the issue body.

Screenshot showing an issue created from a TODO comment.

You can configure the trigger for the Code Action using the GitHub Issues: Create Issue Triggers (setting(githubIssues.createIssueTriggers)) setting.

The default issue triggers are:

```json
"githubIssues.createIssueTriggers": [
  "TODO",
  "todo",
  "BUG",
  "FIXME",
  "ISSUE",
  "HACK"
]
```

## Working on issues

From the Issues view, you can see your issues and work on them.

Screenshot showing an issue and its details in the Issues view.

By default, when you start working on an issue (Start Working on Issue context menu item), a branch will be created for you, as shown in the Status Bar in the image below.

Screenshot showing an active issue and its branch in the Status Bar.

The Status Bar also shows the active issue and if you select that item, a list of issue actions are available such as opening the issue on the GitHub website or creating a pull request.

Screenshot showing actions for the active issue in the Status Bar.

You can configure the name of the branch using the GitHub Issues: Issue Branch Title (setting(githubIssues.issueBranchTitle)) setting. If your workflow doesn't involve creating a branch, or if you want to be prompted to enter a branch name every time, you can skip that step by turning off the GitHub Issues: Use Branch For Issues (setting(githubIssues.useBranchForIssues)) setting.

> [!TIP]
> Learn more about [working with branches](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) to understand branch management, switching between branches, and organizing your development work.

Once you are done working on the issue and want to commit a change, the commit message input box in the Source Control view will be populated with a message, which can be configured with GitHub Issues: Working Issue Format SCM (setting(githubIssues.workingIssueFormatScm)).

## Editor integration

The GitHub Pull Requests and Issues extension also provides user and issue information while you edit.

### Hovers

Hover over an @-mentioned username to see the user's details, or over an issue reference to see its details.

Screenshot showing a hover for a #-mentioned issue number in a code comment.

### Suggestions

Type @ for user suggestions or # for issue suggestions in the editor or commit message input box.

Screenshot showing user and issue suggestions in the editor.

Use setting(githubIssues.queries) to choose which issues appear. Queries use the [GitHub search syntax](https://docs.github.com/search-github/getting-started-with-searching-on-github/understanding-the-search-syntax).

To exclude languages from these suggestions, configure setting(githubIssues.ignoreCompletionTrigger) for issues or setting(githubIssues.ignoreUserCompletionTrigger) for users. Both accept [language identifiers](https://code.visualstudio.com/docs/languages/identifiers.md). For example:

```json
{
  "githubIssues.ignoreCompletionTrigger": [
    "python"
  ]
}
```
