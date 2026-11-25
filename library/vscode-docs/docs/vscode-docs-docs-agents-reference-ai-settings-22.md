---
title: "AI settings reference: Voice and dictation settings (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Voice and dictation settings (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-21.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-23.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Voice and dictation settings (cont. 1).

## Voice and dictation settings (cont. 1)

| Setting and Description | Default |
|------------------------|---------------|
| setting(agents.voice.showTranscript) feature(voice-mode)<br/>Shows the Voice Mode transcript in the chat input while Voice Mode is active. | false |
| setting(agents.voice.liveTranscript) feature(voice-mode)<br/>Shows speech word by word while you are speaking. Requires setting(agents.voice.showTranscript). | false |
| setting(agents.voice.handsFree) feature(voice-mode)<br/>Starts listening again after the agent finishes speaking for a hands-free conversation. | true |
| setting(agents.voice.turn.silenceMs) feature(voice-mode)<br/>Sets the trailing silence, in milliseconds, before Voice Mode ends and sends a turn. Set to -1 to turn off silence-based turn ending. | 800 |
| setting(agents.voice.turn.stopPhrases) feature(voice-mode)<br/>Lists phrases that end and send a turn when spoken at the end of an utterance. | ["send it"] |
| setting(dictation.enabled) feature(built-in-dictation)<br/>Controls whether built-in dictation is available in chat, the Agents window, editors, and terminals. | true |
| setting(dictation.model) feature(built-in-dictation)<br/>Selects the speech recognition model for dictation. | "nemotron-3.5-asr-streaming-0.6b" |
| setting(dictation.showTranscript) feature(built-in-dictation)<br/>Shows interim transcription while you speak. Final text is still inserted when this setting is off. | true |
| setting(dictation.experimental.llmCleanup) feature(built-in-dictation)<br/>Uses a language model to improve punctuation, capitalization, paragraphs, lists, and number formatting in the final transcript. | true |

## Accessibility settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(inlineChat.accessibleDiffView)<br/>Whether the Inline Chat also renders an accessible diff viewer for its changes. | "auto" |
| setting(accessibility.signals.chatRequestSent)<br/>Plays a signal - sound (audio cue) and/or announcement (alert) - when a chat request is made. | { "sound": "auto", "announcement": "auto" } |
| setting(accessibility.signals.chatResponseReceived)<br/>Plays a sound / audio cue when the response has been received. | { "sound": "auto" } |
| setting(accessibility.signals.chatEditModifiedFile)<br/>Plays a sound / audio cue when the file has been modified by chat edits. | { "sound": "auto" } |
| setting(accessibility.signals.chatUserActionRequired)<br/>Plays a sound / audio cue when the user needs to take an action in chat. | { "sound": "auto", "announcement": "auto" } |
| setting(accessibility.signals.confetti)<br/>Plays a joyful sound when chat feedback or marking a session as done displays confetti. | { "sound": "auto" } |
| setting(accessibility.signals.lineHasInlineSuggestion)<br/>Plays a sound / audio cue when the cursor is on a line that has an inline suggestion. | { "sound": "auto" } |
| setting(accessibility.signals.nextEditSuggestion)<br/>Plays a sound / audio cue when a next edit suggestion is available. | { "sound": "auto", "announcement": "auto" } |
| setting(accessibility.verboseChatProgressUpdates)<br/>Provide verbose updates about chat activity. | true |
| setting(accessibility.verbosity.inlineChat)<br/>Provide information about how to access the inline editor chat accessibility help menu and alert with hints that describe how to use the feature when the input is focused. | true |
| setting(accessibility.verbosity.inlineCompletions)<br/>Provide information about how to access the inline suggestions hover and Accessible View. | true |
