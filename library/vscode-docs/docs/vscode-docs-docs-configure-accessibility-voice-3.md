---
title: "Voice support: Configure Voice Mode (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/accessibility/voice.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Voice support: Configure Voice Mode (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice-4.md
---

# Voice support

> Source: https://code.visualstudio.com/docs/configure/accessibility/voice.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Voice support: Configure Voice Mode (cont. 1).

## Configure Voice Mode (cont. 1)

Open the context menu for the Voice Mode button to access its settings, instructions, introduction, microphone selection, and transcript controls. For all available options, see the [Voice Mode and dictation settings](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md).

## Use built-in dictation

feature(built-in-dictation)

On desktop, dictation uses an on-device speech recognition model by default, so you can dictate without sending audio to an online service. In VS Code for the Web, where on-device transcription is not supported, dictation streams audio to the Microsoft AI voice service for cloud transcription. Web dictation requires a network connection and GitHub sign-in.

Built-in dictation is available when AI features are enabled and is turned on by default with the setting(dictation.enabled) setting. On first use on a supported desktop platform, VS Code downloads the default nemotron-3.5-asr-streaming-0.6b speech recognition model. After the download completes, speech recognition works locally and offline.

The on-device model is available on these desktop platforms:

* Windows on x64 and Arm64.
* macOS on Apple silicon.
* Linux on x64 and Arm64 with glibc 2.34 or later.
* Remote workspaces, because speech recognition runs on the local VS Code client.

VS Code asks for microphone access when you start dictation. Only one dictation session can be active at a time.

When a dictation session reaches 20 minutes, VS Code automatically stops dictation and keeps the text transcribed up to that point. The automatic stop is announced to screen reader users.

## Dictate in chat or the Agents window

To dictate a chat prompt, select the microphone button in the chat input or press kb(workbench.action.chat.toggleSpeechToText). Select the button or press the keyboard shortcut again to stop dictation and keep the transcribed text. Dictation inserts text in the input but does not submit the request.

Screenshot showing text entered by dictation in the chat input.

Screenshot showing active dictation listening for speech in the chat input.

Press kb(workbench.action.chat.cancelSpeechToText) to cancel dictation and remove the text from the current dictation session.

On first use, VS Code shows an introduction next to the chat input. To view it again, run Chat: Dictate: Show Introduction from the Command Palette.

## Dictate in an editor

To dictate in a writable editor, run Voice: Start Dictation in Editor or press kb(workbench.action.editorDictation.start). A microphone control appears at the cursor while dictation is active. Run Voice: Stop Dictation in Editor or use the microphone control to stop.

Editor dictation also works in other inputs that use a rich editor, such as the Source Control commit input and pull request comment fields.

> [!NOTE]
> Press and hold a dictation keyboard shortcut to use push-to-talk. Speech recognition remains active until you release the keys.

## Dictate in a terminal

To dictate at a terminal prompt, run Voice: Start Dictation in Terminal from the Command Palette. Run Voice: Stop Dictation in Terminal or use the microphone control to stop and insert the final text.

Terminal dictation adapts speech for command-line input. For example, it removes ordinary punctuation, converts spoken symbol names, and adjusts initial capitalization. Set setting(accessibility.voice.speechTimeout) to a value greater than zero to stop dictation automatically after the specified period of silence.
