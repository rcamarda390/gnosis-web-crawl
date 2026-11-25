---
title: "Automate actions with hooks: Reload environment when directory or files change"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Reload environment when directory or files change."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-5.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-7.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Reload environment when directory or files change.

## Reload environment when directory or files change

Some projects set different environment variables depending on which directory you are in. Tools like [direnv](https://direnv.net/) do this automatically in your shell, but Claude's Bash tool doesn't pick up those changes on its own.

Pairing a SessionStart hook with a CwdChanged hook fixes this. SessionStart loads the variables for the directory you launch in, and CwdChanged reloads them each time Claude changes directory. Both write to CLAUDE_ENV_FILE, which Claude Code runs as a script preamble before each Bash command. Add this to ~/.claude/settings.json:

```json theme={null}
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "direnv export bash > \"$CLAUDE_ENV_FILE\""
          }
        ]
      }
    ],
    "CwdChanged": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "direnv export bash > \"$CLAUDE_ENV_FILE\""
          }
        ]
      }
    ]
  }
}
```

Run direnv allow once in each directory that has an .envrc so direnv is permitted to load it. If you use devbox or nix instead of direnv, the same pattern works with devbox shellenv or devbox global shellenv in place of direnv export bash.

To react to specific files instead of every directory change, use FileChanged with a matcher listing the filenames to watch, separated by |. When building the watch list, Claude Code splits this value into literal filenames rather than evaluating it as a regex. See [FileChanged](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) for how the same value also filters which hook groups run when a file changes. This example watches .envrc and .env in the working directory:

```json theme={null}
{
  "hooks": {
    "FileChanged": [
      {
        "matcher": ".envrc|.env",
        "hooks": [
          {
            "type": "command",
            "command": "direnv export bash > \"$CLAUDE_ENV_FILE\""
          }
        ]
      }
    ]
  }
}
```

## Reload environment when directory or files change (cont. 1)

See the [CwdChanged](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) and [FileChanged](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) reference entries for input schemas, watchPaths output, and CLAUDE_ENV_FILE details.
