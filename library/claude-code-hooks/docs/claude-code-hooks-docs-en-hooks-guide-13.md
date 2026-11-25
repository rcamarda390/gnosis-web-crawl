---
title: "Automate actions with hooks: Filter hooks with matchers (cont. 3)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Filter hooks with matchers (cont. 3)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-12.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-14.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Filter hooks with matchers (cont. 3).

## Filter hooks with matchers (cont. 3)

> [tab] Match MCP tools
>
> MCP tools use a different naming convention than built-in tools: mcp__<server>__<tool>, where <server> is the MCP server name and <tool> is the tool it provides. For example, mcp__github__search_repositories or mcp__filesystem__read_file. Tools from a [plugin-bundled server](https://code.claude.com/docs/en/mcp.md#plugin-provided-mcp-servers) use a scoped server segment instead, such as mcp__plugin_my-plugin_db__query. Use a regex matcher to target all tools from a specific server, or match across servers with a pattern like mcp__.*__write.*. See [Match MCP tools](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) in the reference for the full list of examples.
>
> The command below extracts the tool name from the hook's JSON input with jq and writes it to stderr. Writing to stderr keeps stdout clean for JSON output and sends the message to the [debug log](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md):
>
> ```json theme={null}
> {
>   "hooks": {
>     "PreToolUse": [
>       {
>         "matcher": "mcp__github__.*",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "echo \"GitHub tool called: $(jq -r '.tool_name')\" >&2"
>           }
>         ]
>       }
>     ]
>   }
> }
> ```

> [tab] Clean up on session end
>
> The SessionEnd event supports matchers on the reason the session ended. This hook only fires on the clear reason, set when you run /clear, not on normal exits:
>
> ```json theme={null}
> {
>   "hooks": {
>     "SessionEnd": [
>       {
>         "matcher": "clear",
>         "hooks": [
>           {
>             "type": "command",
>             "command": "rm -f /tmp/claude-scratch-*.txt"
>           }
>         ]
>       }
>     ]
>   }
> }
> ```

#### Filter by tool name and arguments with the if field

The if field uses [permission rule syntax](https://code.claude.com/docs/en/permissions.md) to filter hooks by tool name and arguments together.

## Filter hooks with matchers (cont. 4)

For example, this configuration runs a hook only when Claude uses git commands rather than all Bash commands:

```json theme={null}
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "if": "Bash(git *)",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/check-git-policy.sh"
          }
        ]
      }
    ]
  }
}
```

Whether your hook command runs depends on the shape of your if pattern and the Bash command Claude is invoking:

| if pattern | Bash command | Hook runs? | Why |
| :- | :- | :- | :- |
| Bash(git *) | git push | yes | command name matches |
| Bash(git *) | npm test && git push | yes | each subcommand is checked; git push matches |
| Bash(git *) | echo $(git log) | yes | commands inside $() and backticks are checked; git log matches |
| Bash(git *) | echo $(date) | no | no subcommand matches git * |
| Bash(git push *) | echo $(date) | yes | patterns that specify more than the command name run the hook anyway on $(), backticks, or $VAR |

When Claude Code can't split the Bash input into subcommands, it runs your hook regardless of the pattern. The [Bash matching table](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) covers the command shapes Claude Code can and can't narrow by subcommand. Because the filter is best-effort, use the [permission system](https://code.claude.com/docs/en/permissions.md) rather than a hook to enforce a hard allow or deny.

The if field accepts the same patterns as permission rules: "Bash(git *)", "Edit(*.ts)", and so on. To match multiple tool names, use separate handlers each with its own if value, or match at the matcher level where pipe alternation is supported.

> [!NOTE]
>
> if only works on PreToolUse, PostToolUse, PostToolUseFailure, PermissionRequest, PermissionDenied, and PreSkillShellCommand. If you add it on any other event, the hook doesn't run.
