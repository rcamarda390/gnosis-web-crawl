---
title: "AI language models in VS Code: Use an on-device model in chat"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: Use an on-device model in chat."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-7.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: Use an on-device model in chat.

## Use an on-device model in chat

After the download finishes, VS Code verifies the files and loads the model. Loading can take a few minutes, and the notice above the chat input shows the progress, with a Cancel action. When the model is ready, select Switch to MAI Code 1.1 Flash in the notice, or select the model from the On This Device tab.

Screenshot showing a notice above the chat input that says MAI Code 1.1 Flash is ready on this device, with Not Now and Switch to MAI Code 1.1 Flash buttons.

When you select an on-device model, the model picker and the footer of each response show the model name followed by On-device. On-device responses don't use AI credits, and the response footer shows 0 credits.

Screenshot showing a chat response labeled MAI Code 1.1 Flash On-device with 0 credits, and the model picker showing the on-device model.

To change how the model runs, hover over the model in the On This Device tab and select Details. On the details page, you can:

* Choose the Effort Level: Low, Medium, or High.
* Choose the Context size. The available sizes depend on the GPU memory of your device, and the page shows the estimated memory for the selected size. Changing the context size reloads the model after running responses finish.
* Stop or remove the model by using the icons at the top of the page.

Screenshot showing the details page of an installed on-device model with Effort Level, Context, and Use in Auto options.

## Use an on-device model with auto-model selection

Auto-model selection can route requests to the active on-device model, with cloud fallback. If the on-device model can't respond, model selection falls back to a cloud model before the first output. The change takes effect immediately.

To enable the local model for auto-model selection, enable Use in Auto on the model's details page, or enable setting(chat.copilot.localModel.useInAuto).

Auto-model selection chooses the appropriate model for each request, so many requests continue to use cloud models. Responses that use the local model are labeled On-device. If a model is too slow for auto-model selection on your device, it shows Too slow for Auto. You can still select the model directly.

> [!CAUTION]
> Local models might not use the same safety filters as GitHub Copilot-provided cloud models and might be more susceptible to malicious instructions, especially when [actions are automatically approved](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md).

## Manage on-device models

Use these commands from the Command Palette:

* Chat: Set Up On-Device Model...
* Chat: Make On-Device Model Active...
* Chat: Start On-Device Model
* Chat: Stop On-Device Model
* Chat: Update On-Device Model
* Chat: Resume On-Device Model Download
* Chat: Cancel On-Device Model Download
* Chat: Retry On-Device Model Setup
* Chat: Remove On-Device Model...

Only one on-device model is loaded at a time. Loading another model unloads the active model. Removing a model asks for confirmation.

## Troubleshoot on-device models

If a model can't be set up or loaded, the On This Device tab shows a status, and the notice above the chat input offers actions such as Get llama.cpp, Open Settings, and Retry.

| Status | What to do |
|--------|------------|
| Needs llama.cpp | Install llama.cpp and set setting(chat.copilot.localModel.llamaServerPath) to its llama-server executable. |
| llama.cpp is too old or Needs a newer llama.cpp | Install a newer llama.cpp release, update the setting, and select Retry. |
| GPU driver needed | Install or update the NVIDIA GPU driver. |
| Not enough GPU memory | Choose a smaller context size, or use a device with more GPU memory. |
| GPU memory busy | Close other apps that use the GPU, and then select Retry. |
| Running in another window | The model is already running in another VS Code window. Use it there or stop it first. |
| Not enough disk space | Free up disk space, and then resume the download. |
| Download interrupted | Check your network connection, and then resume the download. |
| Blocked by policy | Your organization's policy blocks the llama.cpp executable. Contact your administrator. |
