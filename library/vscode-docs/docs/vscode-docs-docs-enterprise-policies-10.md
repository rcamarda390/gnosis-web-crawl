---
title: "Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 9)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/policies.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 9)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-11.md
---

# Centrally manage VS Code settings with policies

> Source: https://code.visualstudio.com/docs/enterprise/policies.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 9).

## VS Code enterprise policy reference (cont. 9)

| Policy<br>Setting ID | Description |
|:--|:--|
| DictationEnabled<br>setting(dictation.enabled) | <span data-min-version="1.131">Controls whether dictation is available across the product (chat input, editor, and terminal).</span> |
| DictationLLMCleanup<br>setting(dictation.experimental.llmCleanup) | <span data-min-version="1.136">Controls whether final dictation transcripts are sent to a language model for cleanup.</span> |
| DictationModel<br>setting(dictation.model) | <span data-min-version="1.136">Controls the transcription model used for dictation.</span> |
| AllowedExtensions<br>setting(extensions.allowed) | <span data-min-version="1.96">Specify a list of extensions that are allowed to use. This helps maintain a secure and consistent development environment by restricting the use of unauthorized extensions. More information: https://aka.ms/vscode/enterprise/extensions/allowed</span> |
| ExtensionsAutoUpdate<br>setting(extensions.autoUpdate) | <span data-min-version="1.125">Controls the automatic update behavior of extensions. The updates are fetched from a Microsoft online service.</span> |
| ExtensionsAutoUpdateDelay<br>setting(extensions.autoUpdateDelay) | <span data-min-version="1.125">Controls the delay in hours after an extension update is published before it is automatically installed. Only applies when #extensions.autoUpdate# is set to on. This delay helps avoid installing potentially problematic updates immediately after release.</span> |
| ExtensionGalleryAuthProvider | <span data-min-version="1.137">Configure the authentication provider for the Extensions Marketplace</span> |
| ExtensionGalleryServiceUrl | <span data-min-version="1.99">Configure the Marketplace service URL to connect to</span> |
| CopilotReviewAgent<br>setting(github.copilot.chat.reviewAgent.enabled) | <span data-min-version="1.104">Enables the code review agent.</span> |

## VS Code enterprise policy reference (cont. 10)

| Policy<br>Setting ID | Description |
|:--|:--|
| CopilotReviewSelection<br>setting(github.copilot.chat.reviewSelection.enabled) | <span data-min-version="1.104">Enables code review on current selection.</span> |
| CopilotNextEditSuggestions<br>setting(github.copilot.nextEditSuggestions.enabled) | <span data-min-version="1.99">Whether to enable next edit suggestions (NES). NES can propose a next edit based on your recent changes.</span> |
| McpEnterpriseManagedAuthIdp | <span data-min-version="1.122">The OAuth/OIDC IdP configuration used for enterprise-managed Model Context Protocol (MCP) server authentication.</span> |
| EnableFeedback<br>setting(telemetry.feedback.enabled) | <span data-min-version="1.99">Enable feedback mechanisms such as the issue reporter, surveys, and other feedback options.</span> |
| TelemetryLevel<br>setting(telemetry.telemetryLevel) | <span data-min-version="1.99">Controls the level of telemetry.</span> |
| UpdateMode<br>setting(update.mode) | <span data-min-version="1.67">Configure whether you receive automatic updates. The updates are fetched from a Microsoft online service.</span> |
| UpdateRestartWhenIdle<br>setting(update.restartWhenIdle) | <span data-min-version="1.145">Controls whether to restart automatically to apply a downloaded update after the screen has been locked for a minute while on power, keeping the machine from going to sleep until then. The restart only happens if every window can be restored exactly as it was, for example when no terminal process, task, debug session, chat request, or agent session is running, and it does not take focus from another application. Only supported on macOS.</span> |
| BrowserChatTools<br>setting(workbench.browser.enableChatTools) | <span data-min-version="1.110">When enabled, chat agents can use browser tools to open and interact with pages in the Integrated Browser.</span> |
