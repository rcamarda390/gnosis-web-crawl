---
title: "Hooks reference: Hook handler fields (cont. 10)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Hook handler fields (cont. 10)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-13.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-15.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Hook handler fields (cont. 10).

## Hook handler fields (cont. 10)

SessionStart at launch, including with --continue or --resume, and every Setup event fire before the session's MCP servers are available to hooks. Claude Code skips their mcp_tool hooks without calling the tool, and the debug log records mcp_tool hooks are not available for the 'SessionStart' hook event (no MCP client context), or the same message naming Setup. When SessionStart fires again later in the session, after /clear or a compaction, its mcp_tool hooks run. For anything the session needs at launch, use a type: "command" hook on SessionStart instead.

#### Prompt and agent hook fields

In addition to the common fields, prompt and agent hooks accept these fields:

| Field | Required | Description |
| :- | :- | :- |
| prompt | yes | Prompt text to send to the model. Use $ARGUMENTS as a placeholder for the hook input JSON. Escape with a backslash to include literal text: \$1.00 renders as $1.00 |
| model | no | Model to use for evaluation. Defaults to the model Claude Code uses for [background functionality](https://code.claude.com/docs/en/model-config.md#environment-variables) |

## Reference scripts by path

Use these placeholders to reference hook scripts relative to the project or plugin root, regardless of the working directory when the hook runs:

* ${CLAUDE_PROJECT_DIR}: the project root where the session started. Claude Code also sets this variable in the environment of [stdio MCP servers](https://code.claude.com/docs/en/mcp.md#option-3-add-a-local-stdio-server) and plugin LSP servers.
* ${CLAUDE_PLUGIN_ROOT}: the plugin's installation directory, for scripts bundled with a [plugin](https://code.claude.com/docs/en/plugins/overview.md). See [plugin environment variables](https://code.claude.com/docs/en/plugins/manifest-reference.md#environment-variables) for how the path behaves across updates.
* ${CLAUDE_PLUGIN_DATA}: the plugin's [persistent data directory](https://code.claude.com/docs/en/plugins/components.md#path-variables-and-persistent-data), for dependencies and state that should survive plugin updates.

> [!NOTE]
>
> Worktrees are different. If Claude enters a [worktree](https://code.claude.com/docs/en/worktrees.md) during the session, Claude Code keeps ${CLAUDE_PROJECT_DIR} where it was and passes the worktree path to your hooks a different way:
>
> * ${CLAUDE_PROJECT_DIR} stays put: it still points at the project root where the session started, so a command such as ${CLAUDE_PROJECT_DIR}/.claude/hooks/check-style.sh still runs the script in the main checkout.
> * cwd follows Claude: the cwd field in the hook's input JSON is the worktree root after Claude enters a worktree, and the new directory after Claude runs cd. Read it when a hook needs to know which directory Claude is working in.
>
> For a worktree session that you start from the desktop app, see [What worktrees share with the main checkout](https://code.claude.com/docs/en/worktrees.md#what-worktrees-share-with-the-main-checkout) for where ${CLAUDE_PROJECT_DIR} points.
