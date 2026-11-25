---
title: ".clineignore (deprecate soon)"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/clineignore.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use .clineignore (deprecate soon)."
relates_to:
  - by-subject/cline/customization/cline-customization-clineignore-2.md
---

# .clineignore (deprecate soon)

> Source: https://docs.cline.bot/customization/clineignore.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use .clineignore (deprecate soon).

> Control which files and directories Cline can access in your project. This feature will be deprecated soon.

> [!WARNING]
>
> .clineignore will be deprecated soon.
>
> .clineignore filters what Cline loads automatically, but it is not a security or access-control boundary — ignored files can still be read via explicit @ mentions or shell commands. We're moving away from it as a supported feature.

## Enforcing .clineignore with a Hook

While .clineignore is being phased out as a built-in feature, you can keep using the same file — and get a stronger, enforced restriction than the original ever provided — with a PreToolUse hook. The original .clineignore only filtered automatic context loading; the hook script below actively blocks the tool call whenever a file read (read_files), edit (editor, apply_patch), or shell command (run_commands) targets a file matching a .clineignore pattern.

## Install in the VS Code extension

Hooks in the extension live in .clinerules/hooks/ (workspace) or ~/Documents/Cline/Hooks/ (global), must be named exactly after their event with no file extension, and need a shebang and the executable bit:

```bash theme={"system"}
mkdir -p .clinerules/hooks
curl -o .clinerules/hooks/PreToolUse https://raw.githubusercontent.com/cline/cline/main/sdk/examples/hooks/PreToolUse_ClineignoreGuard.sh
chmod +x .clinerules/hooks/PreToolUse
```

Then check Enable Hooks in Cline's feature settings.

## Install in the CLI

The CLI discovers hooks from .cline/hooks/ in the workspace (or ~/.cline/hooks/ globally, or a custom --hooks-dir):

```bash theme={"system"}
mkdir -p .cline/hooks
curl -o .cline/hooks/PreToolUse.sh https://raw.githubusercontent.com/cline/cline/main/sdk/examples/hooks/PreToolUse_ClineignoreGuard.sh
chmod +x .cline/hooks/PreToolUse.sh
```

## List the files to protect

Add a .clineignore file at your workspace root. Patterns use .gitignore syntax — directories, globs, and ! negations all work:

```text theme={"system"}
# .clineignore
.env
.env.*
secrets/
*.pem
```

When Cline tries to touch a matching file, the hook cancels the tool call before it runs — the file is never accessed, and the current task run stops. In the extension you'll see the PreToolUse hook row followed by an Aborted status; in the CLI the run ends. Send a follow-up message to continue the conversation.

The hook records the block reason in its output:

```json theme={"system"}
{
  "cancel": true,
  "errorMessage": "Blocked read_files: .env matched a .clineignore pattern, so Cline may not access it. Update .clineignore if access should be allowed."
}
```

## The hook script

The script handles both hook payload shapes (the extension's preToolUse.parameters and the CLI's tool_call.input), evaluates paths with real gitignore semantics via git check-ignore scoped to .clineignore alone, and also blocks attempts to modify .clineignore itself so the agent cannot un-ignore files. It requires jq and git — though git is used purely as a pattern matcher, so your workspace does not need to be a git repository.
