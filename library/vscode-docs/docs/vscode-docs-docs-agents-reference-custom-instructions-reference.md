---
title: "Custom instructions reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom instructions reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference-2.md
---

# Custom instructions reference

> Source: https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom instructions reference.

Use this reference to look up instruction file formats, locations, activation rules, and settings for your agent harness. For a first setup, examples, and verification steps, see [Use custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md).

## Supported formats and locations

The selected [agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md), not the language model, determines instruction support. The following table lists common project formats. Paths are relative to the repository root unless noted.

| Harness | Project instructions | Targeted instructions |
|---------|----------------------|-----------------------|
| Copilot | .github/copilot-instructions.md or AGENTS.md | .github/instructions//*.instructions.md or nested AGENTS.md files |
| Anthropic Claude | CLAUDE.md or .claude/CLAUDE.md | Markdown files in .claude/rules |
| OpenAI Codex | AGENTS.md | AGENTS.md files along the path to the session's working directory |
| Local feature(local-harness) | .github/copilot-instructions.md, AGENTS.md, or CLAUDE.md | .github/instructions//*.instructions.md or Markdown files in .claude/rules |

AGENTS.md is a cross-agent instruction format. It is not a custom agent definition, and its discovery rules differ by harness. If your team uses multiple harnesses, choose a shared supported format where possible and keep any separate copies consistent.

Some harnesses support additional native formats. See the [Copilot instruction locations](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions), [Claude instruction locations](https://code.claude.com/docs/en/memory), and [Codex instruction discovery](https://developers.openai.com/codex/guides/agents-md) for their runtime-specific rules.

## User instructions

User instructions contain personal guidance across projects. ~ refers to the home directory on the machine where the agent runs.

| Harness | Personal project-independent guidance |
|---------|---------------------------------------|
| Copilot | ~/.copilot/copilot-instructions.md for general guidance; ~/.copilot/instructions/**/*.instructions.md for modular instructions |
| Anthropic Claude | ~/.claude/CLAUDE.md for general guidance; ~/.claude/rules for modular rules |
| OpenAI Codex | AGENTS.md in the Codex home directory, which defaults to ~/.codex |
| Local feature(local-harness) | Instructions in the VS Code user profile, created through the Agent Customizations editor |

Harness user folders are separate from VS Code profile storage and don't roam through Settings Sync. To move existing profile instructions, see [user customization migration](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

To sync Local profile instructions across devices, turn on [Settings Sync](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md), run Settings Sync: Configure from the Command Palette (kb(workbench.action.showCommands)), and select Prompts and Instructions.

## Additional search locations

The editor searches instruction directories recursively, so .github/instructions can contain subfolders for languages, teams, or modules.

The setting(chat.instructionsFilesLocations) setting adds search locations. It remains supported, and the editor forwards instructions from additional configured locations to Agent Host harnesses. Prefer native harness folders for portability: GitHub Copilot CLI and the GitHub Copilot app don't inherit editor settings. See [migrate configured locations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

For Local sessions that open a subfolder of a repository, setting(chat.useCustomizationsInParentRepositories) enables discovery from the parent repository. This setting doesn't control other harnesses. See [monorepo discovery](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).

## File syntax

Project files such as .github/copilot-instructions.md, AGENTS.md, and CLAUDE.md contain Markdown instructions and don't require YAML frontmatter.
