---
title: "git git-diff: OPTIONS (cont. 5)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-diff
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-diff: OPTIONS (cont. 5)."
relates_to:
  - by-subject/git/general/git-git-diff.md
  - by-subject/git/general/git-git-diff-4.md
  - by-subject/git/general/git-git-diff-6.md
---

# git git-diff

> Source: https://git-scm.com/docs/git-diff · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-diff: OPTIONS (cont. 5).

## OPTIONS (cont. 5)

This configures how whitespace is ignored when performing the move detection for --color-moved. It can be set by the diff.colorMovedWS configuration setting. These modes can be given as a comma separated list:

  no

Do not ignore whitespace when performing move detection.  ignore-space-at-eol

Ignore changes in whitespace at EOL.  ignore-space-change

Ignore changes in amount of whitespace. This ignores whitespace at line end, and considers all other sequences of one or more whitespace characters to be equivalent.  ignore-all-space

Ignore whitespace when comparing lines. This ignores differences even if one line has whitespace where the other line has none.  allow-indentation-change

Initially ignore any whitespace in the move detection, then group the moved code blocks only into a block if the change in whitespace is the same per line. This is incompatible with the other modes.       --no-color-moved-ws

Do not ignore whitespace when performing move detection. This can be used to override configuration settings. It is the same as --color-moved-ws=no.  --word-diff[=<mode>]

By default, words are delimited by whitespace; see --word-diff-regex below. The <mode> defaults to plain, and must be one of:

  color

Highlight changed words using only colors. Implies --color.  plain

Show words as [-removed-] and {added}. Makes no attempts to escape the delimiters if they appear in the input, so the output may be ambiguous.  porcelain

Use a special line-based format intended for script consumption. Added/removed/unchanged runs are printed in the usual unified diff format, starting with a +/-/  character at the beginning of the line and extending to the end of the line. Newlines in the input are represented by a tilde ~ on a line of its own.  none

Disable word diff again.

Note that despite the name of the first mode, color is used to highlight the changed parts in all modes if enabled.

## OPTIONS (cont. 6)

The --word-diff option operates by taking the same line-by-line diff that is produced without the option and computing word-by-word changes within each hunk. This may produce a larger diff than a dedicated word-diff tool would. If Git acquires a different implementation in the future, the output may change. Note that this is similar to the --diff-algorithm option, which may also change the output.   --word-diff-regex=<regex>

Use <regex> to decide what a word is, instead of considering runs of non-whitespace to be a word. Also implies --word-diff unless it was already enabled.

Every non-overlapping match of the <regex> is considered a word. Anything between these matches is considered whitespace and ignored(!) for the purposes of finding differences. You may want to append |[^[:space:] ] to your regular expression to make sure that it matches all non-whitespace characters. A match that contains a newline is silently truncated(!) at the newline.

For example, --word-diff-regex=. will treat each character as a word and, correspondingly, show differences character by character.

The regex can also be set via a diff driver or configuration option, see [gitattributes[5] ](/docs/gitattributes) or [git-config[1] ](/docs/git-config). Giving it explicitly overrides any diff driver or configuration setting. Diff drivers override configuration settings.   --color-words[=<regex>]

Equivalent to --word-diff=color plus (if a regex was specified) --word-diff-regex=<regex>.  --no-renames

Turn off rename detection, even when the configuration file gives the default to do so.  --rename-empty  --no-rename-empty

Whether to use empty blobs as rename source.  --check
