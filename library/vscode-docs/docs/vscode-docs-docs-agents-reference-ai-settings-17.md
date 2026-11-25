---
title: "AI settings reference: Agent Host (cont. 4)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Agent Host (cont. 4)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-16.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-18.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Agent Host (cont. 4).

## Agent Host (cont. 4)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.agentHost.shellTool.initScript.enabled) feature(agent-host-shell-initialization)<br/>Load ~/.bashrc on macOS and Linux or your PowerShell profiles on Windows before each SDK shell command in local Copilot harness sessions. With [Python Environments](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md) installed and setting(python-envs.terminal.autoActivationType) set to shellStartup, also activate the selected workspace environment. This does not apply to remote sessions or the Agent Host custom terminal tool. | false |
| setting(chat.editor.codex.preferAgentHost) _(Experimental)_<br/>Use the Codex harness integration for sessions opened from the Chat view instead of the OpenAI extension. Only one Codex implementation appears per window. Requires setting(chat.agentHost.codexAgent.enabled) and prompts for a restart when changed. | false |

## Agent merge

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.agentMerge.enabled) _(Experimental)_<br/>Enable [agent merge](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) and its commands. Agent merge monitors a session's pull request and can ask the agent to address selected blockers. | false |
| setting(chat.agentMerge.addressReviews) _(Experimental)_<br/>Address unresolved review threads, changes-requested reviews, and new pull request comments from repository maintainers or the Copilot pull request reviewer. | true |
| setting(chat.agentMerge.fixCI) _(Experimental)_<br/>Ask the agent to fix failed required CI checks. | true |
| setting(chat.agentMerge.resolveConflicts) _(Experimental)_<br/>Ask the agent to update branches that are behind and resolve merge conflicts. | true |
| setting(chat.agentMerge.mergePullRequest) _(Experimental)_<br/>Control whether agent merge merges or enqueues the pull request when it is ready. always merges after any selected maintenance work, ifUnchanged merges only until an agent repair turn changes the pull request, and never turns off automatic merging. | "never" |
| setting(chat.agentMerge.mergeMethod) _(Experimental)_<br/>Select the merge method. auto uses the first repository-compatible method in this order: squash, merge commit, or rebase. You can also require squash, merge, or rebase. | "auto" |
| setting(chat.agentMerge.replyAttribution) _(Experimental)_<br/>Include an automated-reply attribution in review-thread replies posted by agent merge. | true |

## Inline chat settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(inlineChat.defaultModel)<br/>Configure the default language model for editor inline chat. The model you select persists during the session, but resets to this configured default after VS Code reloads. | N/A |
| setting(inlineChat.askInChat)<br/>When a file belongs to an active chat editing session, use "Ask in Chat" in the Chat view instead of opening regular inline chat when you press kb(inlineChat.start). When disabled, always opens regular inline chat. | true |
| setting(inlineChat.finishOnType)<br/>Finish an editor inline chat session when typing outside of changed regions. | false |
| setting(inlineChat.holdToSpeech)<br/>Holding the editor inline chat keyboard shortcut (kb(inlineChat.start)) automatically enables speech recognition. | true |
| setting(editor.inlineSuggest.syntaxHighlightingEnabled)<br/>Show syntax highlighting for inline suggestions. | true |
| setting(inlineChat.affordance) _(Experimental)_<br/>Show a visual hint when you select text to help start inline chat. off: no hint, editor: shows at cursor position with lightbulb. | "off" |

## Code review settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(github.copilot.chat.reviewSelection.enabled)<br/>Enable code review with AI for an editor text selection. | true |
| setting(github.copilot.chat.reviewSelection.instructions)<br/>Custom instructions that are added to requests for reviewing the current editor selection with AI. | [] |
