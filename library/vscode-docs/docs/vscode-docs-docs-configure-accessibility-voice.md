---
title: "Voice support"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/accessibility/voice.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Voice support."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice-2.md
---

# Voice support

> Source: https://code.visualstudio.com/docs/configure/accessibility/voice.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Voice support.

Visual Studio Code supports spoken agent conversations with Voice Mode and built-in dictation that converts your speech to text in chat, the Agents window, editors, and terminals.

## Use Voice Mode

feature(voice-mode)

Voice Mode is a feature that lets you have a hands-free, spoken conversation with an agent while it works on your code. Unlike dictation, which only converts speech to text, Voice Mode also reads the agent's responses aloud and listens for follow-up requests.

To start a voice conversation, enable setting(agents.voice.enabled), open the chat view or the Agents window, and select the Voice Mode button in the chat input. You can also focus the chat input and press kb(agentsVoice.startVoiceInChat).

On first use, allow microphone access and follow the introduction to select a microphone and preview the available voices. Voice Mode sends your request to the chat or agent session where you start it and uses that session's selected model and attached files. To continue the conversation in another session, open the destination session and explicitly start Voice Mode there. Spoken requests to switch sessions are submitted as ordinary chat requests and don't change the active session automatically.

When setting(agents.voice.handsFree) is enabled, Voice Mode starts listening again after the agent finishes speaking. While the agent is speaking, start speaking or press kb(agentsVoice.pushToTalk) to interrupt the response and continue the conversation.

> [!NOTE]
> Voice Mode is rolling out gradually and might not be available to every eligible account immediately. Hosted Voice Mode requires an eligible individual GitHub Copilot plan and is not available with Copilot Business or Copilot Enterprise. The OpenAI bring your own key (BYOK) option can be used without hosted Voice Mode entitlement when client BYOK is permitted. Organizations can turn off Copilot preview features or restrict client BYOK by policy.

## Use your own OpenAI key

Voice Mode can use an OpenAI Live model with your own API key. This Experimental option uses your OpenAI account and incurs OpenAI usage charges. Your account and organization policies must permit client BYOK.

1. [Add an OpenAI model from the built-in provider](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) and enter your OpenAI API key.

1. Set setting(agents.voice.useBYOKVoiceModel) to an OpenAI Live model ID that your key can access, such as gpt-live-1. Model access depends on your OpenAI account and key.

1. Start Voice Mode from the chat or agent session that you want to use.

Leave setting(agents.voice.useBYOKVoiceModel) empty to use hosted Voice Mode. If you configure a BYOK model and the key, model, or policy check fails, Voice Mode reports the error and doesn't silently switch to the hosted service.

The OpenAI Live model handles the spoken conversation. The model selected in the chat or agent session remains the coding model that processes your requests.

On the first successful OpenAI Live connection in each profile, a notice identifies OpenAI as the voice provider. The notice doesn't repeat when you reconnect or restart. To check the active provider later, hover over the Voice Mode button.
