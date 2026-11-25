---
title: "Custom agent file reference: Body"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom agent file reference: Body."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference-5.md
---

# Custom agent file reference

> Source: https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom agent file reference: Body.

## Body

The Markdown body contains the instructions the agent follows, such as its task, guidelines, and expected output.

When you select the custom agent in the Chat view, its body instructions are added after your custom instructions and take precedence if they conflict.

### Local file and tool references

feature(local-harness)

In Local, reference files with Markdown links or #file: syntax. Relative paths resolve from the custom agent file. Use ~ or ~/ to reference your home folder, and use Unix-style / separators to keep paths portable across operating systems.

```markdown
Follow the [review checklist](./review-checklist.md).
Use #file:~/copilot/security-guidelines.md for security reviews.
```

In Local, reference a tool with #tool:<tool-name>, such as #tool:web/fetch.

### Copilot body placeholders

Copilot file editing recognizes these case-sensitive placeholders:

| Placeholder | Meaning |
|-------------|---------|
| {{cwd}} | Current working directory. |
| {{homedir}} | Your home directory. |
| {{configDir}} | Copilot configuration directory. |
| {{grepToolName}} | Effective file-content search tool name. |
| {{globToolName}} | Effective file-globbing tool name. |
| {{shellToolName}} | Effective shell tool name. |
| {{shellCommandExamples}} | Shell-appropriate command examples. |

The editor provides completions, hovers, and highlighting for recognized placeholders and identifies unknown placeholder-like values. Local #file: and #tool: references are identified as unsupported for Copilot. Use ordinary Markdown links for file references and the tools frontmatter field to configure tools instead.

## Tool list priority

In Local, a prompt file's tools list takes precedence over the custom agent's tools list. Other harnesses don't load prompt files. For the full order, see [Tool list priority](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files.md).

## Claude agent format

Agent files in .claude/agents use plain .md files and the [Claude subagents format](https://code.claude.com/docs/en/sub-agents).

| Field | Description |
|-------|-------------|
| name | Required unique agent identifier using lowercase letters and hyphens. |
| description | Required description of when to delegate to the agent. |
| tools | Comma-separated allowed tool names, such as "Read, Grep, Glob, Bash". If omitted, the agent inherits all tools. |
| disallowedTools | Comma-separated tool names to block. |
| model | sonnet, opus, haiku, or inherit (default). |
| permissionMode | default, acceptEdits, dontAsk, bypassPermissions, or plan. |
| skills | Skills to load into the agent's context at startup. |
| mcpServers | MCP servers available to the agent. |
| hooks | Hooks that run at configured points in this agent's workflow. |
| memory | Persistent memory scope: user, project, or local. |

The Claude harness implements these fields according to its provider documentation. When Local loads a Claude-format agent, it maps supported Claude tool and model names to their VS Code equivalents. This compatibility does not make all Claude runtime features available in Local.

## Related resources

* [Create and manage custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md)
* [Use subagents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md)
* [Configure agent hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md)
* [Compare agent harnesses](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md)
