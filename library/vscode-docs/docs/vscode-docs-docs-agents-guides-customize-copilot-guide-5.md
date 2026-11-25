---
title: "Configure AI for your codebase: Custom agents for specialized roles"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure AI for your codebase: Custom agents for specialized roles."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide-6.md
---

# Configure AI for your codebase

> Source: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure AI for your codebase: Custom agents for specialized roles.

## Custom agents for specialized roles

Create a custom agent when you repeatedly need a distinct role with a consistent scope, expected output, or tool configuration. Use project or scoped instructions for additional coding conventions rather than creating a role for them.

The researcher in the API project example traces a request through the code and returns findings before you decide what to change.

Adapt the researcher's role to your needs and use the file location and tool configuration for your harness:

{% tabs id="customization-harness" %}
{% tab label="Copilot" %}

Save the adapted researcher example as .github/agents/researcher.agent.md. Keep its tools allowlist limited to the intended reading and search tools rather than tools that can edit files, run commands, or delegate work.

{% /tab %}
{% tab label="Claude" %}

Create .claude/agents/researcher.md using the Claude agent format. Adapt the research instructions and restrict the tools to Read, Grep, and Glob. Learn more about [Claude custom agents and tool access](https://code.claude.com/docs/en/sub-agents#available-tools).

{% /tab %}
{% tab label="Codex" %}

Save the research instructions in .github/agents/researcher.agent.md. The Codex integration in VS Code loads the role instructions from this file, but doesn't use its tools frontmatter as a tool allowlist. Treat the no-edit instruction as guidance, not enforcement. Review [Codex permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) before using the agent.

{% /tab %}
{% /tabs %}

Save the file and select the researcher from the agents dropdown in a new chat with the same harness. Ask it to explain an API request flow. Review its findings and tool activity.

For a complete test procedure and guidance on refining the agent's role, see [Verify your custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md).

## Skills for repeatable procedures

Use an agent skill when you repeatedly explain the same multi-step procedure. Package the procedure for an agent to use rather than creating a separate role just to repeat that workflow. Use scoped instructions instead when you need a convention for particular files, not a procedure to carry out.

To run an agent task on a recurring schedule rather than invoke it yourself, [create an automation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md).

The validate-change skill in the API project example packages the process of selecting and running relevant checks, then summarizing their results.

Adapt that complete SKILL.md file to your repository's process. Use the directory for your harness below. A skill can also include scripts, templates, and other resources; see the [testing skill and report template](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) for a multi-file example.

{% tabs id="customization-harness" %}
{% tab label="Copilot" %}

Store the skill at .github/skills/validate-change/SKILL.md, with its supporting files in the same skill directory.

{% /tab %}
{% tab label="Claude" %}

Store the skill at .claude/skills/validate-change/SKILL.md, with its supporting files in the same skill directory.

{% /tab %}
{% tab label="Codex" %}

Store the skill at .agents/skills/validate-change/SKILL.md, with its supporting files in the same skill directory.

{% /tab %}
{% /tabs %}

Review the skill and all supporting files. Keep its name consistent with the directory name, and use the description to explain when the workflow is useful. In a fresh chat, select validate-change from the / menu and give it a small task. If you also want automatic selection, try a matching request separately without naming the skill. See [Verify a skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md).
