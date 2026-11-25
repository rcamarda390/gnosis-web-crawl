---
title: "Use prompt files in VS Code: Sync user prompt files across devices"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/prompt-files.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use prompt files in VS Code: Sync user prompt files across devices."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files-3.md
---

# Use prompt files in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/prompt-files.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use prompt files in VS Code: Sync user prompt files across devices.

## Sync user prompt files across devices

VS Code can sync your user prompt files across multiple devices by using [Settings Sync](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md).

To sync your user prompt files, enable Settings Sync and run Settings Sync: Configure from the Command Palette (kb(workbench.action.showCommands)). Select Prompts and Instructions from the list of settings to sync.

## Tips for writing effective prompts

* Clearly describe what the prompt should accomplish and what output format is expected.

* Provide examples of the expected input and output to guide the AI's responses.

* Use Markdown links to reference custom instructions rather than duplicating guidelines in each prompt.

* Take advantage of built-in variables like ${selection} and input variables to make prompts more flexible.

* Use the editor play button to rerun the same task after changing a prompt.

## Related resources

* [Create custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md)
* [Configure agent tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md)
* [Community contributed instructions, prompts, and custom agents](https://github.com/github/awesome-copilot)
