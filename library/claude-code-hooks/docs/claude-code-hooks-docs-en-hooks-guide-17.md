---
title: "Automate actions with hooks: Hooks and permission modes (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Hooks and permission modes (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-16.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-18.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Hooks and permission modes (cont. 1).

## Hooks and permission modes (cont. 1)

> [!NOTE]
>
> Your machine might lack [managed settings](https://code.claude.com/docs/en/settings.md#check-what-your-organization-enforces) and a [managed-mcp.json file](https://code.claude.com/docs/en/managed-mcp#deploy-managed-mcp-json), and your session might not use [/login credentials](https://code.claude.com/docs/en/authentication#authentication-precedence) for a Team or Enterprise plan. In that setup, a [mod](https://code.claude.com/docs/en/plugins/mods/overview.md) can approve a call your PreToolUse hook blocked. A session that runs on an API key or a long-lived [CLAUDE_CODE_OAUTH_TOKEN](https://code.claude.com/docs/en/authentication#generate-a-long-lived-token) instead isn't using that login, even when that login is stored.
>
> In plan mode, a mod can approve such a blocked call only when it's read-only, so not a file edit. For the cases where a mod's approval doesn't get past your rules and hooks, see [Extend permissions with hooks](https://code.claude.com/docs/en/permissions.md#precedence-among-rules-hooks-and-mods).

## Hook not firing

The hook is configured but never executes.

* Run /hooks and confirm the hook appears under the correct event
* For a hook in a skill's frontmatter, invoke the skill or ask Claude to, then run /hooks again. /hooks doesn't list hooks from a skill that hasn't been invoked in the session. If /hooks still doesn't list the hook, check for other causes, such as [frontmatter that didn't parse](https://code.claude.com/docs/en/skills.md#skill-not-triggering) or one of the [limits on skill hooks](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md)
* Check that the matcher pattern matches the tool name exactly. Matchers are case-sensitive
* Verify you're triggering the right event type: PreToolUse fires before tool execution, PostToolUse fires after. A PermissionRequest hook fires when Claude Code is about to ask you for permission; see the limitations for the non-interactive cases

## Hook error in output

You see a message like "PreToolUse hook error: ..." in the transcript.

* Your script exited with a non-zero code unexpectedly. Test it manually by piping sample JSON:
  ```bash theme={null}
  echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | ./my-hook.sh
  echo $?  # Check the exit code
  ```
* If you see "command not found", use absolute paths or ${CLAUDE_PROJECT_DIR} to reference scripts. To avoid shell quoting entirely, add "args": [] to switch to [exec form](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md), which spawns the script directly without a shell
* If you see "jq: command not found", install jq or use Python/Node.js for JSON parsing
* If the message includes blocking because Git Bash wasn't found, you're on Windows, Claude Code didn't find Git Bash, and the failed or timed-out hook blocked the tool call. See [Failed hooks on Windows without Git Bash](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) for the fixes
* If the notice shows a JSON validation message, your hook's stdout parsed as JSON but failed schema validation. If it shows a JSON parse message, the stdout looked like a JSON object but wasn't valid JSON. Both happen even on exit 0.

  To fix a parse failure, build the payload with a JSON encoder such as jq instead of string concatenation, so quotes and backslashes inside values are escaped. The reference's [Exit code output](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) section covers the exit-code and JSON combinations
* If the script isn't running at all, make it executable: chmod +x ./my-hook.sh
