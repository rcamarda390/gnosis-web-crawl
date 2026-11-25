---
title: "Customize GitLab Duo Agent Platform"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/customize
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12"
task: "Use Customize GitLab Duo Agent Platform."
relates_to:
---

# Customize GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform/customize · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Customize GitLab Duo Agent Platform.

You can customize the Agent Platform to match your workflow, coding standards, or project requirements.

## Customization options

| Method | AI features[^support-varies-where] | Use cases | Supported in |
|--------|--------------------------|-----------|--------------|
| [Use custom rules](https://docs.gitlab.com/user/duo_agent_platform/custom_rules.md) to provide instructions. | - GitLab Duo Chat<br>- Agents<br>- Flows, excluding Code Review Flow | - Apply personal preferences.<br>- Enforce team standards. | - GitLab UI<br>- Editor extensions<br>- GitLab Duo CLI |
| [Create an AGENTS.md file](https://docs.gitlab.com/user/duo_agent_platform/agents_md.md) to provide instructions. | - GitLab Duo Chat<br>- Flows, excluding Code Review Flow | - Account for project-specific context.<br>- Organize a monorepo.<br>- Enforce directory-specific conventions. | - GitLab UI<br>- Editor extensions<br>- GitLab Duo CLI<br>- Non-GitLab AI coding tools |
| [Create MR review instructions](https://docs.gitlab.com/user/duo_agent_platform/review_instructions.md) to ensure consistent and specific code review standards in your project. | - Code Review Flow | Apply:<br>- Language-specific review rules.<br>- Security standards.<br>- Code quality requirements.<br>- File-specific guidelines. | - GitLab UI |
| [Create Agent Skills](https://docs.gitlab.com/user/duo_agent_platform/agent_skills.md) to provide skills. | - GitLab Duo Chat<br>- Flows, excluding Code Review Flow | - Provide shareable skills<br>- Add custom slash commands | - GitLab UI<br>- Editor extensions<br>- GitLab Duo CLI<br>- Non-GitLab AI coding tools |
| [Create workspace subagents](https://docs.gitlab.com/user/duo_agent_platform/workspace_subagents.md) to define specialized agents. | - Developer Flow | - Delegate focused tasks, like reviews or research, to specialized agents. | - GitLab UI<br>- GitLab Duo CLI |

[^support-varies-where]: Support varies by where you use these features.
    For more information, see the documentation for each customization method.

## Best practices

When you customize the Agent Platform, apply the following best practices:

- Start with minimal, clear, and simple instructions, and add more as needed.
  Keep the instruction file as short as possible.
- Make sure the instructions are specific and actionable. Provide examples as
  needed.
- Choose the method that matches your use case.
- Combine multiple methods to tailor and control how GitLab Duo behaves.
- If you use multiple methods, consider the following file structure for your project:

  ```plaintext
  Project root directory
  |─ AGENTS.md                         # Applies to multiple Duo features
  |- skills/<skill-name>/
     |─ SKILL.md                       # Applies to multiple Duo features
  |─ .agents/agents/
     |─ <subagent-name>.md             # Workspace subagents for the Developer Flow
  |─ .gitlab/duo/
     |─ chat-rules.md                  # Custom Chat-specific rules
     |─ mr-review-instructions.yaml    # Custom code review standards
     |─ ...                            # Other configuration as needed
  ```

  You can include other configuration files in the .gitlab/duo/ folder, such as
  [custom flow definitions](https://docs.gitlab.com/user/flows/custom.md), or an
  [MCP server configuration](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) file.
- Document your choices in comments to explain why certain instructions exist.
- Protect customization files with [Code Owners](https://docs.gitlab.com/project/codeowners/_index.md) to manage changes.

## Related topics

- [Hooks for GitLab Duo CLI](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize.md)
