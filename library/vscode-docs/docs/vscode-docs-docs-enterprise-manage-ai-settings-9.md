---
title: "Manage AI settings in enterprise environments: Configure models and data handling"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments: Configure models and data handling."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-10.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments: Configure models and data handling.

## Configure models and data handling

### Set a default chat model

Set the ChatDefaultModel policy to choose the default model for new conversations. This policy controls setting(chat.defaultModel) and accepts auto, a model family name, or a full model ID.

Developers can select another model for an individual conversation. Reopened conversations keep their saved model.

For defaults delivered through Copilot enterprise-managed settings, see Set managed model defaults.

### Control dictation data

Use the following policies to control whether [dictation](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md) audio and transcripts leave the developer's device.

| Policy | Setting | Behavior |
|--------|---------|----------|
| DictationEnabled | setting(dictation.enabled) | Controls whether built-in dictation is available. |
| DictationModel | setting(dictation.model) | Selects an on-device model or the mai cloud transcription service. |
| DictationLLMCleanup | setting(dictation.experimental.llmCleanup) | Controls whether final transcripts are sent to a language model for cleanup. |

To keep dictation audio on the device, set DictationModel to nemotron-3.5-asr-streaming-0.6b. In VS Code for the Web, where on-device transcription is not supported, this policy makes dictation unavailable.

To prevent transcript text from being sent to a language model, set DictationLLMCleanup to false. For more information, see [Dictation privacy](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md).

## Enable or disable hooks

Hook controls depend on the selected harness. For Copilot harness sessions, use Policy Hooks and the managed hook-source controls below.

The ChatHooks policy enforces setting(chat.useHooks). In Copilot sessions, setting it to false stops repository hooks and hooks declared by custom agents. It does not stop user hooks, policy hooks, or hooks that the runtime loads from installed plugin folders. Do not treat it as a global hook-disable policy. Review [hook execution controls](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) and verify the sources your developers use.

> [!NOTE]
> For Local harness sessions: feature(local-harness) Set the ChatHooks policy to false to disable hook execution in that harness.

<a name="use-the-sdk-harness-for-policy-hooks"></a>

#### Verify Policy Hook coverage

Copilot Policy Hooks apply to Copilot harness sessions, which use the Copilot SDK hook implementation. Confirm that developers select Copilot from the [Session Target UI control](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) before relying on these hooks for enforcement. Test the required hook behavior in the session that will perform the work.

Local harness feature(local-harness) sessions do not load SDK Policy Hooks. Configuring hooks for one harness does not enforce them in another harness. See [hook compatibility](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md).

When moving to Copilot, inventory policy hooks, managed plugins, and any permitted user or repository hooks. Convert and test their scripts as well as their configuration. See [Migrate hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).
