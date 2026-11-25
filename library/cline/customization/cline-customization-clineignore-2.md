---
title: ".clineignore (deprecate soon): The hook script (cont. 1)"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/clineignore.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use .clineignore (deprecate soon): The hook script (cont. 1)."
relates_to:
  - by-subject/cline/customization/cline-customization-clineignore.md
  - by-subject/cline/customization/cline-customization-clineignore-3.md
---

# .clineignore (deprecate soon)

> Source: https://docs.cline.bot/customization/clineignore.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use .clineignore (deprecate soon): The hook script (cont. 1).

## The hook script (cont. 1)

> [accordion] PreToolUse\_ClineignoreGuard.sh (full script)
>
> ```bash theme={"system"}
> #!/usr/bin/env bash
> # Cline Hook: PreToolUse (.clineignore guard)
> # Blocks file reads, edits, and shell commands whose paths match
> # gitignore-style patterns listed in <workspace>/.clineignore.
> #
> # Works with both file-hook payload shapes:
> #   - VS Code extension hooks (.clinerules/hooks/PreToolUse):
> #     .preToolUse.toolName + .preToolUse.parameters (values JSON-stringified)
> #   - CLI / SDK file hooks (.cline/hooks/PreToolUse.sh):
> #     .tool_call.name + .tool_call.input
> #
> # Install (VS Code extension — name must be exactly "PreToolUse"):
> #   mkdir -p .clinerules/hooks
> #   cp PreToolUse_ClineignoreGuard.sh .clinerules/hooks/PreToolUse
> #   chmod +x .clinerules/hooks/PreToolUse
> #   ...and check "Enable Hooks" in Cline's feature settings.
> #
> # Install (CLI):
> #   mkdir -p .cline/hooks
> #   cp PreToolUse_ClineignoreGuard.sh .cline/hooks/PreToolUse.sh
> #   chmod +x .cline/hooks/PreToolUse.sh
> #
> # Then list the files to protect in a .clineignore file at your workspace
> # root using .gitignore syntax (directories, globs, and ! negations work).
> #
> # Requires: jq, git (used only as a pattern matcher; the workspace does not
> # need to be a git repository).
>
> set -eu
>
> input=$(cat)
>
> tool=$(echo "$input" | jq -r '.tool_call.name // .preToolUse.toolName // ""')
>
> # Only guard tools that read or write files or run shell commands.
> case "$tool" in
>   read_files|editor|apply_patch|run_commands) ;;
>   *) echo '{"cancel": false}'; exit 0 ;;
> esac
>
> root=$(echo "$input" | jq -r '.workspaceRoots[0] // empty')
> [ -n "$root" ] || root="$PWD"
> ignore_file="$root/.clineignore"
> if [ ! -f "$ignore_file" ]; then
>   echo '{"cancel": false}'
>   exit 0
> fi
>
> # Normalize the tool input: prefer the rich CLI shape, fall back to the
> # extension's stringified parameters (dejson re-parses those values).
> jq_prelude='

## The hook script (cont. 2)

>   def dejson: if type == "string" then (fromjson? // .) else . end;
>   ((.tool_call.input // .preToolUse.parameters // {}) | dejson) as $in |'
>
> # Collect every candidate path from the tool input.
> case "$tool" in
>   apply_patch)
>     # apply_patch carries its paths inside the patch body headers.
>     paths=$(echo "$input" | jq -r "$jq_prelude"'
>         if ($in | type) == "string" then $in
>         elif ($in | type) == "object" then ($in.input // "" | dejson)
>         else "" end | strings' \
>       | sed -n \
>           -e 's/^\*\*\* Add File: //p' \
>           -e 's/^\*\*\* Update File: //p' \
>           -e 's/^\*\*\* Delete File: //p' \
>           -e 's/^\*\*\* Move to: //p')
>     ;;
>   run_commands)
>     # Conservative shell guard: treat every token of every command as a
>     # candidate path. Catches straightforward access like cat .env
>     # without attempting full shell parsing.
>     paths=$(echo "$input" | jq -r "$jq_prelude"'
>         (if ($in | type) == "string" then [$in]
>          elif ($in | type) == "array" then $in
>          elif ($in | type) == "object" then
>            [($in.commands // $in.command // $in.cmd // empty) | dejson] | flatten
>          else [] end)
>         | .[]
>         | if type == "object"
>           then ((.command // empty), ((.args // []) | dejson | .[]?))
>           else . end
>         | strings' \
>       | tr -s '[:space:];|&()<>' '\n' \
>       | sed -e "s/^[\"']*//" -e "s/[\"']*\$//" \
>       | grep -v '^-' | grep -v '^$' || true)
>     ;;
>   *)
>     # read_files / editor accept a few input shapes:
>     # {files: [{path}]}, {path}, plain strings, string arrays, aliases...
>     paths=$(echo "$input" | jq -r "$jq_prelude"'
>         (if ($in | type) == "string" then [$in]
>          elif ($in | type) == "array" then $in
>          elif ($in | type) == "object" then
>            [$in.path?, $in.file_path?, $in.filePath?]
