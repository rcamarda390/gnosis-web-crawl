---
title: "Use custom instructions in VS Code: Instruction formats and settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/custom-instructions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use custom instructions in VS Code: Instruction formats and settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions-4.md
---

# Use custom instructions in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/custom-instructions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use custom instructions in VS Code: Instruction formats and settings.

## Instruction formats and settings

Use the [Custom instructions reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md) to look up:

* [File formats, locations, and frontmatter](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).
* [Discovery, patterns, and nested instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).
* [Personal instructions and Settings Sync](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).
* [Organization instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).
* [Settings for instructions and generated content](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).

## Troubleshoot instructions

Identify the failure stage before changing your guidance:

| What you observe | What to check |
|------------------|---------------|
| The file isn't listed in the Customizations editor. | Confirm the selected harness, file name, supported location, and whether the session uses the folder containing your changes. |
| The file is discovered but isn't included for the task. | Check frontmatter errors and activation conditions. Test a matching file, or attach the instructions manually. For Local, check the applicable [discovery settings](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md). |
| The file is included but the result doesn't follow it. | Check for contradictory or vague rules. Clarify one rule, repeat the task in a new chat, and compare the actual changes and tool activity. |

The response's References section, where available, helps check inclusion, not compliance. For detailed evidence, follow [instruction diagnostics](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md). Prepare logging before reproducing the issue.

## Related resources

* [Configure AI for your codebase](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md) for a measured create, verify, and share workflow.
* [Custom instructions reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md) for syntax and harness-specific behavior.
* [Agent customization concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md) to choose between instructions, skills, and other customizations.
