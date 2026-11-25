---
title: "AI settings reference: Debugging settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Debugging settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-20.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-22.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Debugging settings.

## Debugging settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(github.copilot.chat.agentDebugLog.fileLogging.enabled) _(Experimental)_<br/>Enable file logging for [agent debug logs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md) in extension host chat sessions. This setting writes debug events to disk for the Agent Debug Logs panel and the [/troubleshoot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md) slash command. Reload the window after changing this setting. | false |
| setting(chat.agentHost.agentDebugLog.enabled) _(Experimental)_<br/>Enable agent debug logging for Agent Host sessions and show their debug events in the Agent Debug Logs panel. Only sessions that run while this setting is enabled are captured. | false |
| setting(github.copilot.chat.copilotDebugCommand.enabled) _(Preview)_<br/>Enables the copilot-debug terminal command. | true |

## Testing settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(github.copilot.chat.setupTests.enabled) _(Experimental)_<br/>Enables the experimental /setupTests intent and prompting in /tests generation. | true |

## Notebook settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(notebook.experimental.generate) _(Experimental)_<br/>Enable the Generate action to create code cells with notebook inline chat. | true |
| setting(github.copilot.chat.notebook.followCellExecution.enabled) _(Experimental)_<br/>Show the currently executing cell in the editor. | false |

## Voice and dictation settings

Learn how to [use Voice Mode and built-in dictation](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md).

| Setting and Description | Default |
|------------------------|---------------|
| setting(agents.voice.enabled) feature(voice-mode)<br/>Controls whether Voice Mode is available for spoken conversations with an agent. | false |
| setting(agents.voice.useBYOKVoiceModel) feature(voice-mode)<br/>Selects an OpenAI Live model for [Voice Mode with your own API key](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md). Leave empty to use hosted Voice Mode. | "" |
| setting(agents.voice.sessionAwareness) feature(voice-mode)<br/>Shares a limited session briefing with OpenAI BYOK Voice Mode so it can answer [session-status questions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md). Changes take effect when Voice Mode reconnects. | true |
| setting(agents.voice.showButton) feature(voice-mode)<br/>Controls whether the Voice Mode button appears in the chat input. The keyboard shortcut remains available when the button is hidden. | true |
| setting(agents.voice.speakResponses) feature(voice-mode)<br/>Controls whether the agent reads responses aloud. Enable setting(agents.voice.showTranscript) to read responses as text when spoken responses are off. | true |
| setting(agents.voice.agentProgress) feature(voice-mode)<br/>Controls whether the agent speaks brief progress updates while it works. | true |
| setting(agents.voice.voice) feature(voice-mode)<br/>Selects the voice that reads agent responses aloud. | "birch_neutral" |
| setting(agents.voice.language) feature(built-in-dictation)<br/>Selects the language for speech recognition, dictation, and spoken responses. Use auto to use the configured display language when supported, or the system or browser locale otherwise. Spoken responses fall back to English when native voice output isn't supported. Language changes take effect immediately. | "auto" |
