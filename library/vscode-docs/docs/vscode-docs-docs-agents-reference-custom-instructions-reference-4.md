---
title: "Custom instructions reference: Local harness settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom instructions reference: Local harness settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference-3.md
---

# Custom instructions reference

> Source: https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom instructions reference: Local harness settings.

## Local harness settings

feature(local-harness)

These settings control Local discovery and activation, not the native discovery rules of other harnesses:

| Purpose | Setting |
|---------|---------|
| Include .github/copilot-instructions.md | setting(github.copilot.chat.codeGeneration.useInstructionFiles) |
| Include matching .instructions.md files | setting(chat.includeApplyingInstructions) |
| Include linked instructions | setting(chat.includeReferencedInstructions) |
| Include workspace-root AGENTS.md | setting(chat.useAgentsMdFile) |
| Discover nested AGENTS.md | setting(chat.useNestedAgentsMdFiles) |
| Include Claude instruction files | setting(chat.useClaudeMdFile) |
| Discover customizations in parent repositories | setting(chat.useCustomizationsInParentRepositories) |

For Claude instruction files, Local checks the workspace-root CLAUDE.md, .claude/CLAUDE.md, ~/.claude/CLAUDE.md, and CLAUDE.local.md. Add personal project files such as CLAUDE.local.md to .gitignore if they shouldn't be shared.

For defaults and additional configuration, see [custom instruction settings](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md). The additional-location setting is described separately under search locations.

## Generated-content settings

Code review, commit message generation, and pull request description generation have separate settings. Each accepts an array of objects with either a text property for an inline rule or a file property for a Markdown file path.

| Scenario | Setting |
|----------|---------|
| Review selected code | setting(github.copilot.chat.reviewSelection.instructions) |
| Generate commit messages (Experimental) | setting(github.copilot.chat.commitMessageGeneration.instructions) |
| Generate pull request descriptions (Experimental) | setting(github.copilot.chat.pullRequestDescriptionGeneration.instructions) |

Settings-based code generation and test generation instructions are deprecated. Use instruction files for those scenarios instead.

## Related resources

* [Use custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) to create and test project guidance.
* [Migrate customizations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) when changing harnesses or storage locations.
* [Debug instruction inclusion](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md) to inspect what reached the model.
