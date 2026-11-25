---
title: "AI settings reference: Code editing settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Code editing settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-3.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Code editing settings.

## Code editing settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(github.copilot.editor.enableCodeActions)<br/>Controls if AI commands are shown as Code Actions when available. | true |
| setting(github.copilot.renameSuggestions.triggerAutomatically)<br/>Generate symbol renaming suggestions. | true |
| setting(github.copilot.enable)<br/>Enable or disable inline suggestions for specified [languages](https://code.visualstudio.com/docs/languages/identifiers.md). | { "*": true, "plaintext": false, "markdown": false, "scminput": false } |
| setting(github.copilot.nextEditSuggestions.enabled)<br/>Enables [next edit suggestions](by-subject/vscode-docs/docs/vscode-docs-docs-editing-ai-powered-suggestions.md) (NES). | true |
| setting(editor.inlineSuggest.edits.allowCodeShifting)<br/>Configure if NES is able to shift your code to show a suggestion. | "always" |
| setting(editor.inlineSuggest.edits.renderSideBySide)<br/>Configure if NES can show larger suggestions side-by-side if possible, or if NES should always show larger suggestions below the relevant code. | "auto" |
| setting(github.copilot.nextEditSuggestions.fixes)<br/>Enable next edit suggestions based on diagnostics (squiggles). For example, missing imports. | true |
| setting(editor.inlineSuggest.edits.showCollapsed)<br/>Show NES code changes in the editor only when you press kbstyle(Tab) to navigate to the suggestion or hover over the gutter arrow. | false |
| setting(editor.inlineSuggest.fontFamily)<br/>Configure the font family for inline completions. | "default" |
| setting(editor.inlineSuggest.showToolbar)<br/>Enable or disable the toolbar that appears for inline completions. | "onHover" |
| setting(editor.inlineSuggest.minShowDelay)<br/>Time in milliseconds to wait before showing inline suggestions. | 0 |

## Chat experience

| Setting and Description | Default |
|------------------------|---------------|
| setting(github.copilot.chat.localeOverride)<br/>Specify a locale for chat responses, such as en or fr. | "auto" |
| setting(github.copilot.chat.useProjectTemplates)<br/>Use relevant GitHub projects as starter projects when using /new. | true |
| setting(github.copilot.chat.terminalChatLocation)<br/>Controls where chat queries from the terminal should be opened. | "chatView" |
| setting(chat.detectParticipant.enabled)<br/>Control detection of [deprecated chat participants](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) in Local harness chat feature(local-harness). Does not apply to the Copilot harness. | true |
| setting(chat.stickyScroll.enabled)<br/>Controls whether the current prompt is pinned to the top of the chat transcript while scrolling. | true |
| setting(chat.editor.fontFamily)<br/>Font family in chat codeblocks. | "default" |
| setting(chat.editor.fontSize)<br/>Font size in pixels in chat codeblocks. | 14 |
| setting(chat.editor.fontWeight)<br/>Font weight in chat codeblocks. | "default" |
| setting(chat.editor.lineHeight)<br/>Line height in pixels in chat codeblocks. | 0 |
| setting(chat.editor.wordWrap)<br/>Toggle line wrapping in chat codeblocks. | "off" |
| setting(chat.fontFamily)<br/>Font family for Markdown content in chat. | "default" |
| setting(chat.fontSize)<br/>Font size in pixels for Markdown content in chat. | 13 |
| setting(chat.verbose)<br/>Show request and completion timestamps in chat. Hover over a completion timestamp to show elapsed response time. | true |
| setting(chat.persistentProgress) _(Experimental)_<br/>Keep a [progress indicator visible until an agent response finishes](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md). Values are off, draw, drawMonochrome, and drawMonochromeNoIcon. | "draw" |
