---
title: "AI settings reference: Source control settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Source control settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-17.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-19.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Source control settings.

## Source control settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(git.addAICoAuthor)<br/>Append a Co-authored-by: Git trailer to commit messages for AI-generated changes. Options: off (no trailer), chatAndAgent (trailer for Copilot Chat or agent mode changes), all (trailer for all AI-generated code, including inline completions). See [AI co-author attribution](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md). | "off" |

## Customization migration settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.customizations.migration.enabled) _(Experimental)_<br/>Show migration actions, hints, compatibility badges, and compatibility details for customizations that the selected harness can't use in their current location or format. | true |

Learn how to [migrate agent customizations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

## Custom instructions settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.instructionsFilesLocations)<br/>Additional instruction locations discovered by the editor and forwarded to Agent Host harnesses. Supported, but not recommended for Copilot workflows because other clients do not inherit this setting. Prefer [native harness locations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). | { ".github/instructions": true, ".claude/rules": true, "~/.copilot/instructions": true, "~/.claude/rules": true } |
| setting(chat.includeApplyingInstructions)<br/>Automatically add instruction files with a matching applyTo pattern to Local chat requests. | true |
| setting(chat.includeReferencedInstructions)<br/>Automatically add instruction files referenced via Markdown links to Local chat requests. | false |
| setting(github.copilot.chat.codeGeneration.useInstructionFiles)<br/>Automatically add custom instructions from .github/copilot-instructions.md to Local chat requests. | true |
| setting(github.copilot.chat.commitMessageGeneration.instructions) _(Experimental)_<br/>Custom instructions for generating commit messages with AI. | [] |
| setting(github.copilot.chat.pullRequestDescriptionGeneration.instructions) _(Experimental)_<br/>Custom instructions for generating pull request titles and descriptions with AI. | [] |
| setting(github.copilot.chat.organizationInstructions.enabled)<br/>Control the Local organization instruction provider. See [organization instruction availability](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md). | true |
