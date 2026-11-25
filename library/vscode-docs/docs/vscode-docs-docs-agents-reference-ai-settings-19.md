---
title: "AI settings reference: Custom instructions settings (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Custom instructions settings (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-18.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-20.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Custom instructions settings (cont. 1).

## Custom instructions settings (cont. 1)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.useCustomizationsInParentRepositories)<br/>Enable discovery of agent customizations (instructions, prompts, agents, skills, hooks) in [parent repository folders](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) for Local sessions. Useful for monorepo setups where you open a subfolder rather than the repository root. | false |
| setting(chat.useHooks) feature(agent-hooks)<br/>Control [hook execution](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) for Local and Copilot sessions. Copilot uses User settings or policy to control repository and custom-agent hooks, not workspace settings. User hooks, policy hooks, and hooks loaded directly from plugin folders still run when this is off. Does not configure Claude or Codex hook execution. | true |
| setting(chat.hooks.showWarnings) _(Preview)_<br/>Show Copilot hook execution errors and warnings in chat. Turning this off does not disable hooks or hide blocked-prompt errors. | true in Insiders; false in Stable |
| setting(chat.hookFilesLocations) feature(agent-hooks)<br/>Configure additional Local hook file locations. Specify folders containing *.json files or individual .json files, using relative or tilde paths. For Copilot, [migrate to a supported hook source](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) instead. | {} |
| setting(chat.useClaudeHooks) feature(agent-hooks)<br/>Enable the Local harness to parse hooks from Claude configuration files. The Local harness ignores Claude matcher values. | false |
| setting(chat.useAgentsMdFile) <br/>Automatically attach instructions from workspace-root AGENTS.md files to chat requests in Local harness sessions only. Does not control [Copilot instruction discovery](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md) or discovery in other harnesses. | true |

## Custom instructions settings (cont. 2)

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.useClaudeMdFile)<br/>Enable or disable using CLAUDE.md files as always-on custom instructions in Local sessions. | true |
| setting(chat.useNestedAgentsMdFiles) feature(nested-agents-md-files)<br/>List AGENTS.md files in workspace subfolders for on-demand loading in Local harness sessions feature(local-harness). Requires setting(chat.useAgentsMdFile) to be enabled. Does not affect other harnesses. | false |

## Reusable prompt files settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.promptFilesLocations) _(Deprecated)_<br/>Configure prompt file locations for the Local harness feature(local-harness). Use [prompt file migration](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) to convert prompts to skills. | { ".github/prompts": true } |
| setting(chat.promptFilesRecommendations) <br/>Enable or disable prompt file recommendations when opening a new chat session. List of key-value pairs of prompt file name and boolean or when clause. | [] |

## Custom agents settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.agentFilesLocations)<br/>Additional custom agent locations discovered by the editor and forwarded to Agent Host harnesses. Supported, but not recommended for Copilot workflows because other clients do not inherit this setting. Prefer [native harness locations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). | { ".github/agents": true, ".claude/agents": true, "~/.copilot/agents": true } |
| setting(github.copilot.chat.cli.customAgents.enabled) <br/>Enable using custom agents in Copilot harness sessions. | false |
| setting(github.copilot.chat.organizationCustomAgents.enabled) <br/>Enable discovery of custom agents defined at the GitHub organization level. | true |
