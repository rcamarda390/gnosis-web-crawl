---
title: ".clineignore (deprecate soon): The hook script (cont. 3)"
category: customization
audience: agent
tags: ["cline"]
source_url: https://docs.cline.bot/customization/clineignore.md
last_reviewed: 2026-11-25
verified_against: "docs.cline.bot snapshot 2026-11-25"
task: "Use .clineignore (deprecate soon): The hook script (cont. 3)."
relates_to:
  - by-subject/cline/customization/cline-customization-clineignore.md
  - by-subject/cline/customization/cline-customization-clineignore-2.md
  - by-subject/cline/customization/cline-customization-clineignore-4.md
---

# .clineignore (deprecate soon)

> Source: https://docs.cline.bot/customization/clineignore.md · Verified against: docs.cline.bot snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use .clineignore (deprecate soon): The hook script (cont. 3).

## The hook script (cont. 3)

>            + (($in.files // []) | dejson | if type == "array" then . else [.] end)
>            + (($in.paths // []) | dejson | if type == "array" then . else [.] end)
>            + (($in.file_paths // []) | dejson | if type == "array" then . else [.] end)
>          else [] end)
>         | .[]
>         | dejson
>         | if type == "object" then (.path // .file_path // .filePath // empty) else . end
>         | strings')
>     ;;
> esac
>
> # Lexically collapse ".", "..", and empty segments of an absolute path, so
> # noncanonical forms like ./.clineignore or secrets/../.env cannot slip
> # past the checks below.
> normalize_abs() {
>   local out="" seg rest="$1/"
>   while [ -n "$rest" ]; do
>     seg="${rest%%/*}"
>     rest="${rest#*/}"
>     case "$seg" in
>       ""|".") ;;
>       "..") out="${out%/*}" ;;
>       *) out="$out/$seg" ;;
>     esac
>   done
>   printf '%s\n' "${out:-/}"
> }
>
> # Make paths canonical and workspace-relative. Paths that resolve outside
> # the workspace are not covered by .clineignore, so they pass through.
> root=$(normalize_abs "$root")
> rel_paths=""
> while IFS= read -r p; do
>   [ -n "$p" ] || continue
>   case "$p" in
>     /*) ;;
>     *) p="$root/$p" ;;
>   esac
>   p=$(normalize_abs "$p")
>   case "$p" in
>     "$root"/*) rel_paths+="${p#"$root"/}"$'\n' ;;
>   esac
> done <<< "$paths"
>
> if [ -z "$rel_paths" ]; then
>   echo '{"cancel": false}'
>   exit 0
> fi
>
> # The guard is only as strong as the ignore file itself: protect
> # .clineignore from modification so the agent cannot un-ignore files.
> if [ "$tool" != "read_files" ] && printf '%s' "$rel_paths" | grep -qx '\.clineignore'; then
>   jq -n --arg tool "$tool" \
>     '{cancel: true, errorMessage: "Blocked \($tool): modifying .clineignore is not allowed. Update it yourself if a file should be un-ignored."}'
>   exit 0
> fi
>
> # Evaluate the paths against .clineignore with real gitignore semantics via

## The hook script (cont. 4)

> # git check-ignore. Running it inside an empty scratch repo scopes the
> # check to .clineignore alone -- the workspace's own .gitignore files are
> # never consulted, and this works even outside a git repository.
> scratch=$(mktemp -d)
> trap 'rm -rf "$scratch"' EXIT
> git init -q "$scratch"
>
> blocked=$(printf '%s' "$rel_paths" \
>   | git -C "$scratch" -c core.excludesFile="$ignore_file" check-ignore --stdin --no-index 2>/dev/null \
>   | paste -sd, -)
>
> if [ -n "$blocked" ]; then
>   jq -n --arg tool "$tool" --arg files "$blocked" \
>     '{cancel: true, errorMessage: "Blocked \($tool): \($files) matched a .clineignore pattern, so Cline may not access it. Update .clineignore if access should be allowed."}'
> else
>   echo '{"cancel": false}'
> fi
> ```

The source lives at [sdk/examples/hooks/PreToolUse_ClineignoreGuard.sh](https://github.com/cline/cline/blob/main/sdk/examples/hooks/PreToolUse_ClineignoreGuard.sh).

> [!NOTE]
>
> This hook covers only part of what .clineignore did — and enforces more than it ever did:
>
> * It blocks file reads, edits, and shell commands — it does not filter search or file-listing results, so it is an access-control boundary rather than a context-reduction tool (the original .clineignore was the reverse).
> * A cancelled tool call stops the current task run with the reason shown; send a follow-up message to continue the conversation.
> * The shell guard is a conservative token check, not a full shell parser: it catches straightforward access like cat .env, but a sufficiently creative command could still slip through. Paths are canonicalized lexically, but symlinks are not resolved — a pre-existing symlink aliasing an ignored file is not caught, so add such aliases to .clineignore too.
> * In the CLI, hooks are disabled in --yolo mode; use --act or --plan.

> [!NOTE]
>
> The rest of this page is the original .clineignore reference, retained for existing users while the feature is phased out.
