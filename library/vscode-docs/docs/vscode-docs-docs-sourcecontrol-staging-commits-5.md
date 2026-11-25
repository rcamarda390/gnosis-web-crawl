---
title: "Staging and committing changes: Review code changes with AI"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/staging-commits.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Staging and committing changes: Review code changes with AI."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits-4.md
---

# Staging and committing changes

> Source: https://code.visualstudio.com/docs/sourcecontrol/staging-commits.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Staging and committing changes: Review code changes with AI.

## Review code changes with AI

After you [set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md), you can use AI to review uncommitted changes. This optional review complements inspecting the diff yourself.

To perform an AI-powered code review of your uncommitted changes:

1. Select the Code Review button in the Source Control view.

Screenshot showing the Code Review button in the Source Control view.

1. Review the generated comments and suggestions, which appear as overlay comments in the editor.

Screenshot showing code review results as overlay comments in the editor.

### Generate commit messages with AI

Select the sparkle icon <i class="codicon codicon-sparkle"></i> in the commit message input box to generate a message. Review and edit it before committing.

Screenshot showing the generate commit message action in the Source Control view.

Commit message generation uses the utility model configured by setting(chat.utilitySmallModel), not the model selected for a chat or agent session. See [utility model configuration and requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md), including setup without a GitHub Copilot account. You can also [configure instructions for generated commit messages](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).

### AI co-author attribution

VS Code can append a Co-authored-by: Git trailer to commits that include AI-generated code. Configure setting(git.addAICoAuthor):

* off (default): don't add an AI co-author trailer.
* chatAndAgent: add the trailer for code generated through chat or agent mode.
* all: add the trailer for AI-generated code, including inline completions.

This setting applies to commits made through the VS Code Git integration, not external Git clients or terminal commands. Co-author trailers also appear in the [Git blame hover](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history.md).

## Inspect source control history

After you create commits, use the Source Control Graph, Git blame information, and Timeline view to understand when and why code changed.

Learn more about [viewing source control history](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history.md).

## Next steps

* [Push your commits](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md) to share them with others.
* [Set unfinished work aside with a stash](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md) before switching tasks.
* [Troubleshoot Git problems](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-troubleshooting.md) when an operation fails.
