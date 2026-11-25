---
title: "Use prompt files in VS Code: Generate a prompt file with AI"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/prompt-files.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use prompt files in VS Code: Generate a prompt file with AI."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files-3.md
---

# Use prompt files in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/prompt-files.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use prompt files in VS Code: Generate a prompt file with AI.

## Generate a prompt file with AI

An agent with file-editing tools can help author a prompt file, even if you use a different harness to write it. Tell the agent that the file will run in a Local session and describe the task, expected output, and storage location. Review the generated file before using it.

Authoring a .prompt.md file in a Copilot session doesn't make that file runnable by the Copilot harness. To reuse a workflow in that harness, [create a skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) or [convert an existing prompt file](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

You can also ask an agent to capture an ongoing conversation as a prompt file for Local sessions. Specify the target harness so that it doesn't create a customization in a format you can't use.

## Use a prompt file in chat

Select Local feature(local-harness) in the Chat view before running the prompt. The following options run prompt files in Local sessions:

* In the Chat view, type / followed by the prompt name in the chat input field. [Agent skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) also appear as slash commands alongside prompt files.

    You can add extra information in the chat input field. For example, /review-api-security src/api identifies the API folder to review.

* Run the Chat: Run Prompt command from the Command Palette (kb(workbench.action.showCommands)) and select a prompt file from the Quick Pick.

* Open the prompt file in the editor, and press the play button in the editor title area. You can choose to run the prompt in the current chat session or open a new chat session.

    This option is useful for quickly testing and iterating on your prompt files.

> [!TIP]
> Use the setting(chat.promptFilesRecommendations) setting to show prompts as recommended actions when starting a new chat session.
>
> Screenshot showing an "explain" prompt file recommendation in the Chat view.

## Verify and refine a prompt file

Test discovery and effectiveness separately:

1. Start a fresh Local chat feature(local-harness) in the workspace where you created the prompt.
1. Type / and confirm that /review-api-security appears. If it does not, follow Troubleshoot prompt files.
1. Run /review-api-security followed by the path to a small API file or folder.
1. Confirm that the result cites files, groups findings by priority, and distinguishes observed controls from missing or uncertain controls.
1. Open the prompt file, adjust instructions that produced an unclear or unsupported result, and use the editor play button to rerun the same request in a new chat.

Discovery only confirms that the Local harness feature(local-harness) found the file. Review the result and tool activity to determine whether the prompt is effective for your task.

## Troubleshoot prompt files

If a prompt is missing or produces an unexpected result:

1. Confirm that the session target is Local feature(local-harness) and that the file has the .prompt.md extension.
1. Confirm that a workspace prompt is in .github/prompts for the open workspace, or that the user prompt is in the current VS Code profile.
1. Check the YAML frontmatter for syntax errors and confirm that configured agents, models, and tools are available.
1. Run the prompt in a fresh chat to avoid context from an earlier task.
1. Open the Agent Debug Log panel from the ellipsis (...) menu in the Chat view to inspect discovery and related errors. Learn more about [troubleshooting AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md).
