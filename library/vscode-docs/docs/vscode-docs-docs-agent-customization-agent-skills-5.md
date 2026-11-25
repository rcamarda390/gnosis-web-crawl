---
title: "Use Agent Skills in VS Code: Verify a skill"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-skills.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use Agent Skills in VS Code: Verify a skill."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-6.md
---

# Use Agent Skills in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-skills.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Agent Skills in VS Code: Verify a skill.

## Verify a skill

Use these checks after installing, copying, creating, or editing a skill.

Start a fresh chat with the intended harness and workspace. If the skill appears in the / menu, run the skill yourself and give it a small task you expect it to handle. Review the tool activity and result to confirm that it uses the expected instructions and resources.

If you want the agent to select the skill automatically, test that separately with a request that matches its description. Discovery and installation make a skill available; they don't guarantee that the agent selects it for every relevant request.

## Skill locations

Store project skills in the repository when you want to share them with contributors. Store personal skills in your home directory to use them across workspaces. Each skill has its own directory containing SKILL.md.

The following table gives a supported project and personal location for each harness, not every directory it recognizes. The Agent Customizations editor offers creation locations for the selected harness.

| Harness | Skill directories |
|---------|-------------------|
| Copilot | Project: .github/skills/<br>Personal: ~/.copilot/skills/ |
| Anthropic Claude | Project: .claude/skills/<br>Personal: ~/.claude/skills/ |
| OpenAI Codex | Project: .agents/skills/<br>Personal: ~/.agents/skills/ |
| Local feature(local-harness) | Project: .github/skills/<br>Personal: ~/.copilot/skills/ |

## Codex

To reuse repository skills with OpenAI Codex, [configure the experimental Codex integration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). In addition to native .agents/skills/ discovery, this integration discovers workspace skills in .github/skills/ before your first prompt, without additional skill-location configuration.

If skills in .github/skills/ have duplicate names across workspace roots, the primary root takes precedence.

The Codex harness is disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits it. Contact the IT team that deployed the settings to discuss access.

## Local

feature(local-harness)

Local sessions also read project skills from .claude/skills/ and .agents/skills/, and personal skills from ~/.claude/skills/ and ~/.agents/skills/.

The deprecated setting(chat.agentSkillsLocations) setting adds other skill locations for Local sessions and remains available for compatibility. When another harness runs in VS Code, the editor forwards skills from these locations. Independent harness clients do not inherit this setting. To use these skills from native locations, [move them to supported locations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

## Monorepos

If you open a subfolder of a monorepo, check the [parent repository discovery requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) before storing skills above the open workspace folder.

## SKILL.md file format

The SKILL.md file is a Markdown file with YAML frontmatter that defines the skill's metadata and behavior.
