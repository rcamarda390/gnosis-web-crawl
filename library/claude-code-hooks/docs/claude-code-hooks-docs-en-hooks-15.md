---
title: "Hooks reference: Reference scripts by path (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Reference scripts by path (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-14.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-16.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Reference scripts by path (cont. 1).

## Reference scripts by path (cont. 1)

Prefer exec form for any hook that references a path placeholder. In shell form, wrap each placeholder in double quotes.

> [tab] Project scripts
>
> This example uses ${CLAUDE_PROJECT_DIR} to run a style checker from the project's .claude/hooks/ directory after any Write or Edit tool call:
>
> ```json theme={null}
> {
>   "hooks": {
>     "PostToolUse": [
>       {
>         "matcher": "Write|Edit",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/check-style.sh",
>             "args": []
>           }
>         ]
>       }
>     ]
>   }
> }
> ```

> [tab] Plugin scripts
>
> Define plugin hooks in hooks/hooks.json with an optional top-level description field. When a plugin is enabled, its hooks merge with your user and project hooks.
>
> This example runs a formatting script bundled with the plugin:
>
> ```json theme={null}
> {
>   "description": "Automatic code formatting",
>   "hooks": {
>     "PostToolUse": [
>       {
>         "matcher": "Write|Edit",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "${CLAUDE_PLUGIN_ROOT}/scripts/format.sh",
>             "args": [],
>             "timeout": 30
>           }
>         ]
>       }
>     ]
>   }
> }
> ```
>
> See the [plugin components reference](https://code.claude.com/docs/en/plugins/components.md#hooks) for details on creating plugin hooks.

## Hooks in skills and agents

In addition to settings files and plugins, hooks can be defined directly in [skills](https://code.claude.com/docs/en/skills.md) and [subagents](https://code.claude.com/docs/en/sub-agents.md) using frontmatter, in the same configuration format as settings-based hooks. How long Claude Code keeps them registered depends on the component:

* Subagent hooks: Claude Code runs them only while that subagent is running and removes them when it finishes. Claude Code converts a Stop hook here to SubagentStop, the event it fires when a subagent completes.
* Skill hooks: these don't run before you or Claude invoke the skill. They're removed when you exit or leave the conversation with a command such as /clear or /resume. To remove one sooner, see once.

This skill defines a PreToolUse hook that matches Bash and runs a security validation script:

```yaml theme={null}
---
name: secure-operations
description: Perform operations with security checks
hooks:
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: '"${CLAUDE_PROJECT_DIR}"/scripts/security-check.sh'
---
```

Subagents use the same format in their YAML frontmatter.

Frontmatter hooks in a project skill follow the same workspace trust rule as hooks in settings files, so they can run under -p in a folder you haven't trusted.

Frontmatter hooks in a project subagent run only after you accept the [workspace trust dialog](https://code.claude.com/docs/en/permissions.md#project-allow-rules-and-workspace-trust) for the folder the agent file came from. A -p session doesn't count as accepting it. [What runs before you trust a folder](https://code.claude.com/docs/en/permissions.md#what-runs-before-you-trust-a-folder) compares this with the settings-file rule, and the subagents page lists [which scopes are exempt](https://code.claude.com/docs/en/sub-agents.md#hooks-in-subagent-frontmatter).

#### Limits on skill hooks

## Hooks in skills and agents (cont. 1)

When a skill's frontmatter hooks don't fire after you or Claude invoke the skill, run /hooks in that session. If it lists them, see [Hook not firing](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md). If it lists none of them, the skill may be under a plugin-only lock or past a hook limit, and runs without any of its frontmatter hooks. Check for each case:
