---
title: "AI language models in VS Code: Use on-device models"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: Use on-device models."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-6.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: Use on-device models.

## Use on-device models

feature(on-device-models)

On-device models let you run a coding model provided by Copilot, currently MAI Code 1.1 Flash, directly on your device in Copilot harness sessions. VS Code uses [llama.cpp](https://github.com/ggml-org/llama.cpp) to serve the model on your device. On-device models bring that capability to Copilot in VS Code, without you having to find, download, and serve a model yourself.

You can use the local model alongside cloud models. Auto-model selection can route suitable requests to the local model, with fallback to a cloud model.

On-device models differ from BYOK local models. Copilot provides and manages on-device models, and they require GitHub sign-in. BYOK local models, such as Ollama, work without sign-in through a provider that you configure.

<video src="images/language-models/on-device-model.mp4" title="Video showing MAI Code 1.1 Flash downloaded from the On This Device tab in the model picker, loaded, and answering a chat prompt on the device." autoplay loop controls muted></video>

## On-device model requirements

* Sign in to GitHub with Copilot access. If you use Copilot Business or Enterprise, your administrator must enable Editor Preview Features in the [Copilot policy settings](https://docs.github.com/en/enterprise-cloud@latest/copilot/managing-copilot/managing-github-copilot-in-your-organization/managing-policies-for-copilot-in-your-organization#enabling-copilot-features-in-your-organization).

* Use a [Copilot harness session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) that runs on your local machine in the Chat view or [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

* Use an NVIDIA GPU with 96 GB or more of GPU memory (VRAM). Devices with unified memory, memory that the GPU shares with the system, count toward this requirement.

* Have about 55 GB of free disk space for MAI Code 1.1 Flash. The download is 52.8 GB, and setup requires 54.8 GB of free space. The details page in the model picker shows the exact size for your device.

* Install a llama.cpp build that supports the model. VS Code does not install llama.cpp. Get a build from the [llama.cpp releases page](https://github.com/ggml-org/llama.cpp/releases). MAI Code 1.1 Flash requires llama.cpp b11658 or later. If the build is too old, the model picker shows notification that a newer version is needed.

## Set up an on-device model

1. Install a llama.cpp build for your platform and GPU.

1. Set setting(chat.copilot.localModel.llamaServerPath) to the absolute path of the llama-server executable. This setting is machine-scoped. VS Code only runs the llama-server executable at this path.

1. Enable setting(chat.copilot.localModel.enabled) feature(on-device-models). When you change this setting, the local Copilot runtime restarts after active responses finish.

1. In a Copilot harness session, open the model picker and select the On This Device tab. Models that are not downloaded appear dimmed with a Download action.

Screenshot showing the On This Device tab in the model picker with MAI Code 1.1 Flash and a Download action.

1. Select the model name to open its details, review the download size, source (Azure ML registry), and license, and then select Download.

Screenshot showing the details page for MAI Code 1.1 Flash with the download size, source, license, and a Download button.

1. Track progress in the notice above the chat input. You can keep using Copilot while the model downloads, and select Pause to pause the download.

Screenshot showing a download progress notice for MAI Code 1.1 Flash above the chat input with a Pause button.

VS Code stores models in ~/.copilot/azureml-models and shares them with other Copilot apps, such as Copilot CLI.
