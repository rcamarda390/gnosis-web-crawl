---
title: "AI language models in VS Code: Use Copilot Fusion"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/language-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI language models in VS Code: Use Copilot Fusion."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models-4.md
---

# AI language models in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/language-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI language models in VS Code: Use Copilot Fusion.

## Use Copilot Fusion

Copilot Fusion chooses models and a workflow to complete your task, so you don't need to select a model for each step. For background on how Fusion differs from Auto and when to use it, see [Copilot Fusion concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md).

For details about orchestration, effort levels, availability, and AI credit usage, see [GitHub Copilot Fusion](https://docs.github.com/en/copilot/concepts/models/copilot-fusion) in the GitHub documentation.

To use Copilot Fusion:

1. Verify that setting(chat.copilot.dynamicAutoTiers.enabled) is enabled in the Settings editor. Changing it restarts the Copilot runtime after active requests finish.

1. Start a new chat with the [Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

1. In the model picker, select Copilot Fusion, then choose an available tier: Standard, High, or Max.

Enabling the setting doesn't grant access to Fusion tiers. If the service doesn't offer a Fusion tier that your account can run, the picker continues to show Auto instead.

## Use model routers

feature(model-routers)

Unlike Auto or Fusion, which choose models for you, a model router uses your own model choices and routing criteria. Define routes for recurring work, such as a faster model for small edits and a reasoning model for multi-file changes.

> [!NOTE]
> Model routers are available in VS Code Insiders for [Copilot harness sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) and are off by default.

## Create and select a router

1. Enable setting(chat.copilot.modelRouter.enabled) in the Settings editor.

1. Open a local folder in the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) and start a Copilot chat.

1. In the model picker, select Routers > Create a Router, or New Router if you already have one.

1. The action adds /model-router to your draft. Describe your routing preferences and send the request:

    ```prompt
    /model-router Use a reasoning model for debugging and multi-file changes, and a faster model for small edits. Choose models available to my account.
    ```

1. Review the router and any file or tool approvals. The skill validates it with check_model_router. Reopen Routers and select your router.

Send a task. The routing line identifies the route, model, and effort. The response footer identifies the answering model.

Open a router's Details to inspect its routes, model configurations, and switching mode. Select its file name to edit it. New and changed files are detected without reloading.
