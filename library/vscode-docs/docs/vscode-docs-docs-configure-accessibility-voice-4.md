---
title: "Voice support: Configure dictation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/accessibility/voice.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Voice support: Configure dictation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice-5.md
---

# Voice support

> Source: https://code.visualstudio.com/docs/configure/accessibility/voice.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Voice support: Configure dictation.

## Configure dictation

Use these settings to configure built-in dictation:

| Setting | Description | Default |
|---------|-------------|---------|
| setting(dictation.enabled) | Controls whether built-in dictation is available. | true |
| setting(dictation.model) | Selects the speech recognition model. | Desktop: "nemotron-3.5-asr-streaming-0.6b"<br>Web: "mai" |
| setting(dictation.showTranscript) | Shows interim transcription while you speak. Final text is still inserted when this setting is off. | true |
| setting(dictation.experimental.llmCleanup) | Uses a language model to improve punctuation, capitalization, paragraphs, lists, and number formatting in the final transcript. | true |
| setting(agents.voice.language) | Provides a language hint for dictation. Use auto to use the system language. | "auto" |
| setting(accessibility.voice.speechTimeout) | Stops terminal dictation after the specified number of milliseconds of silence. Set to 0 to keep listening. | 0 |

To choose an input device, run Chat: Dictate: Select Microphone from the Command Palette. The microphone selection applies to all dictation surfaces.

### Add dictation instructions

You can provide instructions for how the language model cleans up a transcript. For example, you can specify preferred terminology or formatting. Run Voice: Configure Dictation Instructions from the Command Palette to create an instructions file:

* User instructions apply across all workspaces and are stored in ~/.copilot/dictation.md.
* Workspace instructions are stored in .github/dictation.md and apply only when the workspace is trusted.

Dictation instructions apply when setting(dictation.experimental.llmCleanup) is enabled.

### Install the model from a local package

If network restrictions prevent VS Code from downloading the on-device model, download the official CPU model package separately. Then run Chat: Install Dictation Model from Local Package... and select the ZIP file or prepared model folder.

## Understand dictation privacy

On desktop, the default speech recognition model processes microphone audio on your device. After the initial model download, speech recognition does not require an internet connection.

In VS Code for the Web, dictation streams microphone audio to the Microsoft AI voice service for cloud transcription. The on-device model is not available in the web client.

When setting(dictation.experimental.llmCleanup) is enabled, VS Code separately sends the transcript text to a Copilot language model for cleanup. Turn off this setting to prevent the transcript text from being sent for cleanup. This setting does not control the audio that web dictation sends for cloud transcription.

Organizations can enforce these privacy choices with enterprise policies:

* DictationModel controls whether dictation uses the on-device model or streams audio to the cloud transcription service. On the web, a policy that requires the on-device model makes dictation unavailable.
* DictationLLMCleanup controls whether the final transcript is sent to a Copilot language model for cleanup.

To keep both audio and transcript processing on the device, administrators must require the on-device model and turn off language-model cleanup. This configuration makes dictation unavailable in VS Code for the Web. Learn more about [managing AI settings in enterprise environments](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

## VS Code Speech extension

Built-in dictation is not available on these desktop platforms:

* Intel-based Mac computers.
* 32-bit and Arm32 systems.
* Linux distributions that use musl, such as Alpine Linux.

On these platforms, install the [VS Code Speech extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-speech). The extension also provides voice chat, text-to-speech for chat responses, and the "Hey Code" keyword activation feature.
