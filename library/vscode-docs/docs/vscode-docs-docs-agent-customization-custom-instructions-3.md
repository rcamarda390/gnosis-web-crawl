---
title: "Use custom instructions in VS Code: Apply instructions to specific files or tasks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/custom-instructions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use custom instructions in VS Code: Apply instructions to specific files or tasks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions-4.md
---

# Use custom instructions in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/custom-instructions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use custom instructions in VS Code: Apply instructions to specific files or tasks.

## Apply instructions to specific files or tasks

Keep project-wide rules in your main instructions file. Add targeted guidance when, for example, tests need different conventions from application code. The following example scopes Python testing rules to a tests directory.

Start in the Agent Customizations editor with the intended harness selected. Use the steps for your harness below, then adapt the paths and rules to your project.

{% tabs id="instruction-harness" %}
{% tab label="Copilot or Local" %}

1. Run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)) and select Instructions.
1. Select the + button next to Workspace and choose the action for a new instructions file, rather than a project-wide file such as AGENTS.md.
1. Choose .github/instructions if prompted and enter python-tests as the file name.
1. In the generated file, add the following frontmatter and instructions.

Use applyTo to specify which files the instructions apply to:

```markdown
---
applyTo: 'tests/**/*.py'
---
# Python tests

* Reuse fixtures from `tests/conftest.py` instead of duplicating setup.
* Name tests `test_<behavior>_<condition>`.
* Run `python -m pytest <test-file>` after changing a test.
```

The pattern matches tests/test_api.py and tests/unit/test_api.py, but not src/api.py. It is relative to the workspace or project root, not the .github/instructions directory.

If you prefer to create the file directly, save it as .github/instructions/python-tests.instructions.md. Use separate .instructions.md files for guidance that applies to different languages, folders, or tasks.

In Local sessions feature(local-harness), you can also add a description, such as 'Use when creating or updating Python tests.', for task-based discovery. The description is not an extra restriction on applyTo. The agent can load the file by relevance separately from pattern matching.

{% /tab %}
{% tab label="Claude" %}

## Apply instructions to specific files or tasks (cont. 1)

1. Open the Agent Customizations editor with the Claude harness selected and select Instructions.
1. Select the + button next to Workspace and choose the action for a new rules file, rather than the project-wide CLAUDE.md file.
1. Choose .claude/rules if prompted and enter python-tests as the file name.
1. In the generated file, add the following frontmatter and instructions.

Use paths to list the file patterns the rules apply to. Patterns are relative to the project root:

```markdown
---
paths:
  - 'tests/**/*.py'
---
# Python tests

* Reuse fixtures from `tests/conftest.py` instead of duplicating setup.
* Name tests `test_<behavior>_<condition>`.
* Run `python -m pytest <test-file>` after changing a test.
```

The rule targets Python files under tests, including nested directories. Without paths, the rule applies generally.

If you prefer to create the file directly, save it as .claude/rules/python-tests.md. Use separate rules files for guidance that applies to different languages, folders, or tasks.

{% /tab %}
{% tab label="Codex" %}

For nested instructions, use the Agent Customizations editor's Overview section with the Codex harness selected to request the file:

```prompt
Create or update tests/AGENTS.md with Python testing conventions.
Reuse fixtures from conftest.py, name tests test_<behavior>_<condition>,
and run python -m pytest <test-file> after changing a test.
Preserve existing guidance and do not change application code.
```

Review the generated file before using it. Codex uses directory locations rather than applyTo or paths patterns, and these files don't require YAML frontmatter. Keep project-wide instructions in the repository-root AGENTS.md and targeted guidance in the relevant directory.

For example, tests/AGENTS.md contains:

```markdown
# Python tests

* Reuse fixtures from `conftest.py` instead of duplicating setup.
* Name tests `test_<behavior>_<condition>`.
* Run `python -m pytest <test-file>` after changing a test.
```
