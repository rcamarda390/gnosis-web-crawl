---
title: "Inline suggestions from GitHub Copilot in VS Code: Tips & tricks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/ai-powered-suggestions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Inline suggestions from GitHub Copilot in VS Code: Tips & tricks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions-3.md
---

# Inline suggestions from GitHub Copilot in VS Code

> Source: https://code.visualstudio.com/docs/editing/ai-powered-suggestions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Inline suggestions from GitHub Copilot in VS Code: Tips & tricks.

## Tips & tricks

### Context

To give you relevant inline suggestions, Copilot looks at the current and open files in your editor to analyze the context and create appropriate suggestions. Having related files open in VS Code while using Copilot helps set this context and lets Copilot get a bigger picture of your project.

### Guide suggestions with your code

Inline suggestions use the code around your cursor as context. Make your intent clear in the code you want to complete:

* Use descriptive names and comments. Name functions for the behavior they implement. Use a short module comment to explain its purpose, and focused function comments to specify inputs, expected results, or constraints that aren't clear from the name.
* Include the imports you intend to use. Existing imports help indicate the libraries and APIs that fit your project. For example, importing your project's logging library provides a more specific starting point than leaving the logging choice unspecified.
* Provide a representative example. Keep a small, correct example of the intended API or coding pattern in a related open file. This can help when working with an unfamiliar library version. Don't leave temporary sample code in production files.
* Keep patterns consistent and review the result. Suggestions can repeat mistakes in surrounding code as well as useful patterns. Check the proposed APIs, dependencies, and behavior before accepting a suggestion.

## Combine suggestions with chat and agents

Inline suggestions are one way to work with AI, not a choice that locks you out of other approaches:

* For a focused edit described in your own words, use [inline chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-inline-chat.md).

* To ask questions or work through a larger change beside your code, use the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md).

* To assign tasks and manage agent sessions across projects, use the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

You can keep using inline suggestions while working with chat or agents. If you already have an agent conversation, see how to [continue a supported session in another interface](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Settings

### Ghost text suggestions settings

* setting(github.copilot.enable) - enable or disable inline completions for all or specific languages.

* setting(editor.inlineSuggest.fontFamily) - configure the font for the inline completions.

* setting(editor.inlineSuggest.showToolbar) - enable or disable the toolbar that appears for inline completions.

* setting(editor.inlineSuggest.syntaxHighlightingEnabled) - enable or disable syntax highlighting for inline completions.

### Next edit suggestions settings

* setting(github.copilot.nextEditSuggestions.enabled) - enable Copilot next edit suggestions (Copilot NES).

* setting(editor.inlineSuggest.edits.allowCodeShifting) - configure if Copilot NES is able to shift your code to show a suggestion.

* setting(editor.inlineSuggest.edits.renderSideBySide) - configure if Copilot NES can show larger suggestions side-by-side if possible, or if Copilot NES should always show larger suggestions below the relevant code.

     * auto (default): show larger edit suggestions side-by-side if there is enough space in the viewport, otherwise the suggestions are shown below the relevant code.
     * never: never show suggestions side-by-side, always show suggestions below the relevant code.

* setting(github.copilot.nextEditSuggestions.fixes) - enable next edit suggestions based on diagnostics (squiggles). For example, missing imports.

* setting(editor.inlineSuggest.minShowDelay) - Time in milliseconds to wait before showing inline suggestions. Default is 0.

## Next steps

* Discover the key features in the [Quickstart](by-subject/vscode-docs/docs/vscode-docs-docs-agents-quickstart.md).

* Watch the videos in our [VS Code Copilot Series](https://www.youtube.com/playlist?list=PLj6YeMhvp2S5_hvBl2SE-7YCHYlLQ0bPt) on YouTube.
