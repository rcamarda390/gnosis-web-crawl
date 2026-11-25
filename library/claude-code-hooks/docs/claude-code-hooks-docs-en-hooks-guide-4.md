---
title: "Automate actions with hooks: Auto-format code after edits"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Auto-format code after edits."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-3.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-5.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Auto-format code after edits.

## Auto-format code after edits

Automatically run [Prettier](https://prettier.io/) on every file Claude edits, so formatting stays consistent without manual intervention.

This hook uses the PostToolUse event with an Edit|Write matcher, so it runs only after file-editing tools. The command extracts the edited file path with [jq](https://jqlang.org/) and passes it to Prettier. Add this to .claude/settings.json in your project root:

```json theme={null}
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "f=$(jq -r '.tool_input.file_path') && npx prettier --write --ignore-unknown \"$f\""
          }
        ]
      }
    ]
  }
}
```

To test the hook, ask Claude to add a line with single-quoted strings to a JavaScript file, then open the file: with Prettier's default settings, the hook rewrites them to double quotes.

When the hook succeeds, Claude Code shows nothing in the conversation. To confirm the hook ran, check that the edited file is reformatted, or see Check what a hook did.

To reformat a specific file however it changes, including when a Bash command rewrites it, use a [FileChanged](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) hook instead.

> [!NOTE]
>
> The Bash examples on this page use jq for JSON parsing. Install it with brew install jq on macOS, apt-get install jq on Debian and Ubuntu, or see [jq downloads](https://jqlang.org/download/).

## Block edits to protected files

Stop Claude's Edit and Write tools from modifying sensitive files like .env, package-lock.json, or anything in .git/. Claude receives feedback explaining why the edit was blocked, so it can adjust its approach.

This example uses a separate script file that the hook calls. The script checks the target file path against a list of protected patterns and exits with code 2 to block the edit.

1. Create the hook script

Save this to .claude/hooks/protect-files.sh:

```bash theme={null}
#!/bin/bash
# protect-files.sh

INPUT=$(cat)
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')

# Normalize Windows backslash separators so the patterns below match
FILE_PATH="${FILE_PATH//\\//}"

PROTECTED_PATTERNS=(".env" "package-lock.json" ".git/")

for pattern in "${PROTECTED_PATTERNS[@]}"; do
  if [[ "$FILE_PATH" == *"$pattern"* ]]; then
    echo "Blocked: $FILE_PATH matches protected pattern '$pattern'" >&2
    exit 2
  fi
done

exit 0
```

2. Make the script executable on macOS and Linux

Hook scripts must be executable for Claude Code to run them:

```bash theme={null}
chmod +x .claude/hooks/protect-files.sh
```

3. Register the hook

Add a PreToolUse hook to .claude/settings.json that runs the script before any Edit or Write tool call:

```json theme={null}
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/protect-files.sh"
          }
        ]
      }
    ]
  }
}
```

4. Test the hook

Ask Claude to add a comment to your .env file. Claude Code blocks the edit before it runs and passes the script's Blocked: message to Claude as feedback.

## Block edits to protected files (cont. 1)

Claude can still change the protected files with shell commands. To block some of those commands, add an [Edit deny rule](https://code.claude.com/docs/en/permissions#what-read-and-edit-rules-cover) per path under permissions.deny in .claude/settings.json, like Edit(/.env) for the project root's .env.

Even with those rules, Claude can change .env in other ways. To limit which files commands can write to, see [Configure sandboxing](https://code.claude.com/docs/en/sandboxing.md#configure-sandboxing).
