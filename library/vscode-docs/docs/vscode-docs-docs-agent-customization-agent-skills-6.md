---
title: "Use Agent Skills in VS Code: Header (required)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-skills.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use Agent Skills in VS Code: Header (required)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-7.md
---

# Use Agent Skills in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-skills.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Agent Skills in VS Code: Header (required).

## Header (required)

The header is formatted as YAML frontmatter with the following fields:

| Field | Required | Description |
|-------|----------|-------------|
| name | Yes | A unique identifier for the skill. Only lowercase letters, numbers, and hyphens are allowed (for example, webapp-testing). Do not use slashes, colons, dots, or namespace prefixes. Must match the parent directory name. Maximum 64 characters. Names with invalid characters cause the skill to silently fail to load. |
| description | Yes | A description of what the skill does and when to use it. Be specific about both capabilities and use cases to help Copilot decide when to load the skill. Maximum 1024 characters. |
| argument-hint | No | Hint text shown in the chat input field when the skill is invoked as a slash command. Helps users understand what additional information to provide (for example, [test file] [options]). |
| user-invocable | No | Controls whether the skill appears as a slash command in the chat menu. Defaults to true. Set to false to hide the skill from the / menu while still allowing the agent to load it automatically. |
| disable-model-invocation | No | Controls whether the agent can automatically load the skill based on relevance. Defaults to false. Set to true to require manual invocation through the / slash command only. |
| context feature(forked-skill-context) | No | Controls how the skill is loaded. Defaults to inline (the skill's instructions are added to the parent agent's context). Set to fork to run the skill in a dedicated subagent context. See Run a skill in a forked context. |

> [!IMPORTANT]
> When a skill is distributed through a [plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md), the plugin name is automatically used as a command prefix (for example, /my-plugin:test-runner). Do not manually add namespace prefixes to the skill name field. Using prefixes like myorg/skillname or myorg:skillname causes the skill to silently fail to load.

## Body

The skill body contains the instructions, guidelines, and examples that Copilot should follow when using this skill. Write clear, specific instructions that describe:

* What the skill helps accomplish
* When to use the skill
* Step-by-step procedures to follow
* Examples of the expected input and output
* References to any included scripts or resources

You can reference files by using Markdown links or the #file: syntax. For files within the skill directory, use paths relative to the SKILL.md file, such as [test script](https://code.visualstudio.com/docs/agent-customization/test-template.js). To reference your environment user home folder, use ~, or start a path with ~/, such as #file:~/skill-resources/test-template.js. Use Unix-style / path separators to keep skills portable across operating systems.

## Run a skill in a forked context

feature(forked-skill-context)

By default, when VS Code loads a skill, the skill's instructions are added to the parent agent's context window. For large skills, or skills whose intermediate reasoning isn't relevant to the rest of your conversation, you can instead run the skill in a forked context. In a forked context, the skill executes in a dedicated subagent and only its final result is returned to the parent agent. This keeps your main conversation's context clean.

To run a skill in a forked context, set the context field in the SKILL.md frontmatter to fork:

```markdown
---
name: review-pr
description: Review a pull request for code quality, style, and correctness. Use when asked to review a PR.
context: fork
---

# PR review

Follow these steps to review the pull request...
```

Use context: fork for skills that:

* Read many files or run lengthy investigations whose details don't need to stay in the main conversation
* Produce a focused result (such as a summary, a report, or a small set of edits) that the parent agent can act on directly
* Should not influence the parent agent's behavior beyond their final output

> [!NOTE]
> To run a skill in a forked context, enable the setting(github.copilot.chat.skillTool.enabled) setting in VS Code.
