---
title: "AI smart actions in Visual Studio Code: Generate a commit message and PR information"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/copilot-smart-actions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI smart actions in Visual Studio Code: Generate a commit message and PR information."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions-4.md
---

# AI smart actions in Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/copilot-smart-actions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI smart actions in Visual Studio Code: Generate a commit message and PR information.

## Generate a commit message and PR information

Use generated text as a draft that summarizes your verified changes, not as a substitute for reviewing them.

### Generate a commit message

1. Review your changes and stage the files or ranges you intend to commit.
1. In the Source Control view, select Generate Commit Message (sparkle icon) beside the message input.
1. Review and edit the generated message, then commit when you are ready.

If staged changes exist, generation uses those changes. Otherwise, it uses working-tree and untracked changes. The action fills the message input. It doesn't stage files or create a commit.

Screenshot showing the Generate Commit Message action beside the Source Control message input.

### Generate pull request details

Install and sign in to the [GitHub Pull Requests extension](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md), then start [creating a pull request](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md).

Select the sparkle icon next to the PR title field to generate a title and description. Review the draft against the changes and add context that a diff doesn't explain, such as the reason for the change or how you verified it, before creating the PR.

## Resolve merge conflicts with AI (Experimental)

Use this action when combining conflicting changes requires more than accepting one side.

1. Open a conflicted Git file in a regular editor. The action isn't shown in a diff editor or the 3-way merge editor.
1. Select Resolve Conflicts with AI.
1. Review the agent's analysis and edits in the Chat view and editor. The request includes the conflicted files and available Git context.
1. Check that the result preserves the intended behavior, then run the relevant tests.
1. Stage the resolved files and [complete the Git operation](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md).

Screenshot showing a conflicted file and a chat request to resolve it with Git history attached.

For manual alternatives and the meaning of each side during a merge or rebase, see [Resolve merge conflicts](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md).

## Semantic search results (Preview)

Use semantic search when you know what code does but don't know its exact names or text. For example, search for where the application checks whether a user can access a resource.

1. Open the Search view (kb(workbench.view.search)) and enter your query.
1. Run Search with AI from the Command Palette (kb(workbench.action.showCommands)).
1. Open the relevant results and check the code before using it as context for a change.

The action requires an available AI search provider. The Copilot provider requires GitHub sign-in. Configuring only your own model API key doesn't provide it.

Screenshot showing semantic results alongside text matches in the Search view.

The setting(search.searchView.semanticSearchBehavior) setting controls when to request results:

| Value | Behavior |
|-------|----------|
| manual (default) | Request semantic results with Search with AI. |
| runOnEmpty | Request semantic results when text search finds no matches. |
| auto | Request semantic results with every search. |

For related keyword suggestions, turn on setting(search.searchView.keywordSuggestions), which is off by default.

Screenshot showing suggested alternative search terms in the Search view.

To bring results into a conversation, select Search Results from Add Context when your session offers it. You can also use #searchResults where supported.
